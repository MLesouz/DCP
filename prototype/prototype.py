"""DCP local state-machine simulation. NOT a Nostr implementation; no real payments."""
import hashlib, json, secrets, sqlite3, tempfile, time, unittest
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat, PrivateFormat, NoEncryption

def canonical(x): return json.dumps(x, sort_keys=True, separators=(',', ':')).encode()
def digest(x): return hashlib.sha256(x).hexdigest()
def commitment(tx, secret):
    assert len(bytes.fromhex(tx)) == len(bytes.fromhex(secret)) == 32
    return digest(b'DCP-DELIVERY-v1\0'+bytes.fromhex(tx)+bytes.fromhex(secret))
def valid(e, key):
    try:
        body=e['body']; raw=canonical(body)
        if body['issuer']!=key or digest(raw)!=e['id']: return False
        Ed25519PublicKey.from_public_bytes(bytes.fromhex(key)).verify(bytes.fromhex(e['sig']),raw)
        return True
    except Exception: return False

class Agent:
    def __init__(self,path):
        self.path=path; self.db=sqlite3.connect(path)
        self.db.execute('create table if not exists kv(k text primary key,v text)')
        self.db.commit()
        if self.get('key') is None:
            self.put('key',Ed25519PrivateKey.generate().private_bytes(Encoding.Raw,PrivateFormat.Raw,NoEncryption()).hex())
        self.private=Ed25519PrivateKey.from_private_bytes(bytes.fromhex(self.get('key')))
        self.pub=self.private.public_key().public_bytes(Encoding.Raw,PublicFormat.Raw).hex()
    def get(self,k):
        r=self.db.execute('select v from kv where k=?',(k,)).fetchone(); return json.loads(r[0]) if r else None
    def put(self,k,v):
        self.db.execute('insert or replace into kv values(?,?)',(k,json.dumps(v))); self.db.commit()
    def sign(self,kind,tx,epoch,parents=(),**data):
        body=dict(kind=kind,tx=tx,epoch=epoch,issuer=self.pub,parents=list(parents),data=data)
        raw=canonical(body); return dict(body=body,id=digest(raw),sig=self.private.sign(raw).hex())
    def close(self): self.db.close()

class Bus:
    """Three independent in-memory queues; synthetic fault injection, not sockets."""
    def __init__(self): self.relays=[[],[],[]]; self.down=set()
    def send(self,event,drop=(),duplicate=False):
        for i,q in enumerate(self.relays):
            if i not in self.down and i not in drop:
                q.append(event)
                if duplicate:q.append(event)
    def receive(self,reverse=False):
        all_events=[e for i,q in enumerate(self.relays) if i not in self.down for e in q]
        if reverse:all_events.reverse()
        return list({e['id']:e for e in all_events}.values())

class Merchant(Agent):
    def reserve(self,order,courier,deadline):
        b=order['body']; tx=b['tx']; st=self.get(tx) or {'epoch':0,'state':'NEW'}
        if not valid(order,b['issuer']) or b['kind']!='003' or b['data'].get('merchant')!=self.pub: raise ValueError('order')
        if st['state'] not in ('NEW','INVALIDATED'): raise ValueError('active assignment')
        epoch=st['epoch']+1; a=self.sign('007A',tx,epoch,[order['id']],courier=courier,deadline=deadline)
        self.put(tx,dict(epoch=epoch,state='RESERVED',order=order,a=a,courier=courier)); return a
    def commit(self,b,now):
        tx=b['body']['tx']; st=self.get(tx); a=st['a']; body=b['body']
        if not valid(b,st['courier']) or body['kind']!='007B' or body['epoch']!=st['epoch'] or body['parents']!=[a['id']]:raise ValueError('B')
        if st['state']=='COMMIT_PENDING' and st['b']['id']==b['id']: return st['c']
        if st['state']!='RESERVED' or now>=body['data']['deadline']:raise ValueError('expired/state')
        c=self.sign('007C',tx,st['epoch'],[b['id']],courier=st['courier'],deadline=body['data']['deadline'])
        st.update(state='COMMIT_PENDING',b=b,c=c); self.put(tx,st); return c
    def ack(self,d):
        body=d['body']; tx=body['tx']; st=self.get(tx)
        if not st or st['state'] not in ('COMMIT_PENDING','UNCERTAIN','CONTRACTED') or not valid(d,st['courier']) or body['kind']!='007D' or body['epoch']!=st['epoch'] or body['parents']!=[st['c']['id']]:raise ValueError('D')
        st.update(state='CONTRACTED',d=d); self.put(tx,st)
    def uncertain(self,tx):
        st=self.get(tx)
        if st['state']!='COMMIT_PENDING':raise ValueError('state')
        st['state']='UNCERTAIN'; self.put(tx,st)
    def invalidate(self,tx):
        st=self.get(tx)
        if st['state'] not in ('RESERVED','COMMIT_PENDING','UNCERTAIN','CONTRACTED'):raise ValueError('custody/state')
        st['state']='INVALIDATED'; self.put(tx,st)
    def pickup(self,d):
        tx=d['body']['tx']; self.ack(d); st=self.get(tx)
        e=self.sign('009',tx,st['epoch'],[d['id']],courier=st['courier'])
        st.update(state='PICKED_UP',pickup=e); self.put(tx,st); return e
    def deliver(self,e):
        body=e['body']; tx=body['tx']; st=self.get(tx); data=body['data']; auth=data['authorization']; ab=auth['body']; order=st['order']
        if st['state']!='PICKED_UP' or not valid(e,st['courier']) or body['kind']!='010' or body['epoch']!=st['epoch'] or set(body['parents'])!={st['pickup']['id'],auth['id']}:raise ValueError('delivery state')
        if not valid(auth,order['body']['issuer']) or ab['kind']!='RECEIPT_AUTH' or ab['tx']!=tx or ab['epoch']!=st['epoch'] or ab['parents']!=[st['c']['id']] or ab['data']['secret']!=data['secret'] or commitment(tx,data['secret'])!=order['body']['data']['commitment']:raise ValueError('consumer proof')
        st.update(state='DELIVERED',delivery=e); self.put(tx,st)

class Courier(Agent):
    def prepare(self,a,merchant,now,deadline):
        body=a['body']; st=self.get('capacity')
        if not valid(a,merchant) or body['kind']!='007A' or body['data']['courier']!=self.pub or now>=body['data']['deadline'] or deadline<=now:raise ValueError('A')
        if st and st['state']=='RESERVED' and st['a']['id']==a['id'] and now<st['deadline']:return st['b']
        if st and (st['state']=='COMMITTED' or (st['state']=='RESERVED' and now<st['deadline'])):raise ValueError('capacity')
        b=self.sign('007B',body['tx'],body['epoch'],[a['id']],deadline=deadline)
        self.put('capacity',dict(state='RESERVED',a=a,b=b,deadline=deadline,merchant=merchant));return b
    def confirm(self,c,now):
        st=self.get('capacity'); body=c['body']; b=st['b']
        if not valid(c,st['merchant']) or body['kind']!='007C' or body['tx']!=b['body']['tx'] or body['epoch']!=b['body']['epoch'] or body['parents']!=[b['id']] or body['data']['courier']!=self.pub:raise ValueError('C')
        if st['state']=='COMMITTED' and st['c']['id']==c['id']:return st['d']
        if st['state']!='RESERVED' or now>=st['deadline']:raise ValueError('late commit')
        d=self.sign('007D',body['tx'],body['epoch'],[c['id']]); st.update(state='COMMITTED',c=c,d=d); self.put('capacity',st);return d
    def receipt(self,pickup,auth):
        b=pickup['body'];return self.sign('010',b['tx'],b['epoch'],[pickup['id'],auth['id']],authorization=auth,secret=auth['body']['data']['secret'])

class Consumer(Agent):
    def order(self,merchant):
        tx=secrets.token_hex(32); s=secrets.token_hex(32); self.put(tx,s)
        return self.sign('003',tx,0,merchant=merchant,commitment=commitment(tx,s))
    def authorize(self,c):
        b=c['body'];return self.sign('RECEIPT_AUTH',b['tx'],b['epoch'],[c['id']],secret=self.get(b['tx']))

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); p=Path(self.tmp.name)
        self.m=Merchant(p/'m.db');self.c=Courier(p/'c.db');self.u=Consumer(p/'u.db'); self.bus=Bus();self.o=self.u.order(self.m.pub);self.tx=self.o['body']['tx']
    def tearDown(self):
        for x in (self.m,self.c,self.u):x.close()
        self.tmp.cleanup()
    def handshake(self):
        a=self.m.reserve(self.o,self.c.pub,15); b=self.c.prepare(a,self.m.pub,1,20);c=self.m.commit(b,2);d=self.c.confirm(c,3);return a,b,c,d
    def test_normal(self):
        a,b,c,d=self.handshake(); p=self.m.pickup(d);e=self.c.receipt(p,self.u.authorize(c));self.m.deliver(e);self.assertEqual(self.m.get(self.tx)['state'],'DELIVERED')
    def test_ack_loss_offline(self):
        a,b,c,d=self.handshake();self.bus.down={0,1,2};self.bus.send(d);self.assertFalse(self.bus.receive());self.m.uncertain(self.tx);self.m.pickup(d);self.assertEqual(self.m.get(self.tx)['state'],'PICKED_UP')
    def test_late_commit(self):
        a=self.m.reserve(self.o,self.c.pub,15);b=self.c.prepare(a,self.m.pub,1,20);c=self.m.commit(b,2)
        with self.assertRaises(ValueError):self.c.confirm(c,20)
    def test_restart(self):
        a,b,c,d=self.handshake();path=self.c.path;self.c.close();self.c=Courier(path);self.assertEqual(self.c.confirm(c,99),d);path=self.m.path;self.m.close();self.m=Merchant(path);self.m.pickup(d)
    def test_stale_epoch(self):
        a,b,c,d=self.handshake();self.m.uncertain(self.tx);self.m.invalidate(self.tx);self.m.reserve(self.o,self.c.pub,50)
        with self.assertRaises(ValueError):self.m.pickup(d)
    def test_no_consumer(self):
        a,b,c,d=self.handshake();p=self.m.pickup(d);fake=self.m.sign('RECEIPT_AUTH',self.tx,1,[c['id']],secret=self.u.get(self.tx))
        with self.assertRaises(ValueError):self.m.deliver(self.c.receipt(p,fake))
    def test_tampered_secret(self):
        a,b,c,d=self.handshake();p=self.m.pickup(d);fake=self.u.sign('RECEIPT_AUTH',self.tx,1,[c['id']],secret=secrets.token_hex(32))
        with self.assertRaises(ValueError):self.m.deliver(self.c.receipt(p,fake))
    def test_duplicate_and_reorder(self):
        a,b,c,d=self.handshake();self.bus.down={0};self.bus.send(d,duplicate=True);self.bus.send(c);self.bus.send(b);self.bus.send(a);events=self.bus.receive(reverse=True);self.assertEqual(len(events),4);remaining={e['id']:e for e in events};seen={self.o['id']};applied=[]
        while remaining:
            ready=[e for e in remaining.values() if set(e['body']['parents'])<=seen];self.assertTrue(ready)
            for e in ready:seen.add(e['id']);applied.append(e['body']['kind']);del remaining[e['id']]
        self.assertEqual(applied,['007A','007B','007C','007D'])
    def test_double_capacity(self):
        a,b,c,d=self.handshake();m2=Merchant(Path(self.tmp.name)/'m2.db')
        try:
            o2=self.u.order(m2.pub);a2=m2.reserve(o2,self.c.pub,60)
            with self.assertRaises(ValueError):self.c.prepare(a2,m2.pub,4,30)
        finally:m2.close()
    def test_missing_commit_and_expired_reservation(self):
        a=self.m.reserve(self.o,self.c.pub,15);b=self.c.prepare(a,self.m.pub,1,20);c=self.m.commit(b,2);self.bus.send(c,drop=(0,1,2));self.assertFalse(self.bus.receive())
        m2=Merchant(Path(self.tmp.name)/'m2.db')
        try:
            o2=self.u.order(m2.pub);a2=m2.reserve(o2,self.c.pub,50);self.c.prepare(a2,m2.pub,21,35)
            with self.assertRaises(ValueError):self.c.confirm(c,22)
        finally:m2.close()
    def test_pickup_replay(self):
        a,b,c,d=self.handshake();self.m.pickup(d)
        with self.assertRaises(ValueError):self.m.pickup(d)
    def test_consumer_restart(self):
        a,b,c,d=self.handshake();path=self.u.path;self.u.close();self.u=Consumer(path);p=self.m.pickup(d);self.m.deliver(self.c.receipt(p,self.u.authorize(c)))

if __name__=='__main__': unittest.main(verbosity=2)
