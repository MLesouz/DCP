# DCP — protótipo lógico local 0.1

Executar: Python 3.10+; instalar `cryptography` e rodar `python prototype.py`.

**Escopo**: agentes de comerciante, entregador e consumidor; 007A/B/C/D; bloqueio local persistente em SQLite, geração de atribuição, apresentação direta de ACK, segredo gerado pelo consumidor e autorização assinada. 3 filas independentes em memória simulam perda, duplicação, indisponibilidade e reordenação. Os testes usam relógio lógico. A capacidade é simplificada para uma corrida por vez.

**Não é implementação Nostr**: assinatura Ed25519 em JSON próprio apenas para ensaio lógico, não Schnorr BIP-340/NIP-01; não há WebSocket, relays reais, NIP-44/59, QR visual, certificados de delegação, sequência por emissor completa, protocolo de reenvio distribuído, pagamento, PIN, compensação financeira, recuperação da chave mestra nem criptografia em repouso. As chaves de teste são armazenadas em SQLite sem proteção; não usar dados ou credenciais reais. Os testes são sequenciais e não demonstram segurança concorrente multi-dispositivo, atomicidade distribuída ou garantia contra agentes maliciosos em geral. O teste de reordenação é de dependências causais em memória, não um motor DAG completo. O teste de conluio apresenta autorização assinada pelo comerciante mesmo com o segredo correto; verifica a exigência de assinatura do consumidor.

**Medição**: `resultados.txt` registra execução do conjunto de testes, não latência de rede nem SLA. Testes reais de relay, concorrência e interoperabilidade são a próxima etapa.

A especificação pública está em [DCP-RF-R00](../specifications/DCP-RF-R00.md). Não é versão de produção nem foi auditada.

Licença: MIT (ver LICENSE).
