# DCP — Genesis Paper

*Um protocolo de comércio que ninguém possui. Commerce without masters.*

**M. Lesouz** · 10 de dezembro de 2026 · DCP-WP-R02 · Proposta experimental aberta à colaboração

## Preâmbulo — A soberania das trocas

O comércio não é uma concessão do Estado nem uma propriedade das corporações. É uma manifestação espontânea da cooperação humana. Dois indivíduos que decidem voluntariamente trocar os frutos do seu trabalho não deveriam depender da autorização de um terceiro para isso.

A concentração do poder econômico, monetário e informacional criou estruturas em que pessoas produtivas dependem de instituições capazes de definir sozinhas as condições de sua participação no mercado. O Bitcoin deu uma resposta tecnológica à centralização monetária. O DCP propõe investigar uma resposta à centralização das relações comerciais.

Seus fundamentos são a autopropriedade, a propriedade privada, a liberdade contratual, as trocas voluntárias, o princípio da não agressão e a responsabilidade individual.

Não somos contrários ao lucro. Somos contrários aos privilégios compulsórios. Não somos contrários às empresas. Somos contrários à dependência estrutural de instituições insubstituíveis. Não pretendemos criar uma nova autoridade econômica, pública ou privada.

Propomos construir uma infraestrutura em que a liberdade individual não dependa da benevolência de quem exerce o poder, mas esteja incorporada à própria arquitetura do sistema. Nenhum fundador terá direito sobre as transações realizadas por outras pessoas. Nenhuma instituição terá autoridade tecnológica absoluta sobre a rede. O protocolo permanecerá aberto ao uso, à contestação, à experimentação e à bifurcação, inclusive contra a vontade de seus próprios criadores.

O DCP nasce de uma convicção: **a cooperação humana não precisa de senhores.**

As seções seguintes mostram como esses princípios podem ser materializados em engenharia, e onde ainda não sabemos como fazê-lo.

## Resumo

O DCP (Decentralized Commerce Protocol) é um protocolo aberto para pedidos, contratação de entregas e comprovação de entrega entre comerciantes, consumidores e entregadores, sem plataforma proprietária. Usa o Nostr para identidade e transporte, aceita qualquer meio de pagamento (Pix, Bitcoin, Lightning) e não cobra comissão no nível do protocolo.

O DCP não pretende eliminar empresas, lucro ou intermediários. Seu objetivo é verificável na própria arquitetura: **impedir dependências obrigatórias e reduzir o custo de substituir qualquer fornecedor**. Logística, arbitragem, hospedagem e busca continuam existindo como mercados concorrentes, todos construídos sobre uma base que nenhum deles controla.

Este documento traz quatro contribuições técnicas:

1. Contratação logística bilateral em quatro mensagens, com gerações de atribuição, sem exigir consenso global.
2. Eventos contratuais assinados dentro do envelope privado NIP-59. Assim, a privacidade não destrói a evidência.
3. Comprovante de entrega baseado num segredo gerado pelo consumidor e numa autorização assinada por ele, resistente a conluio entre comerciante e entregador.
4. Identidade em duas camadas: uma chave mestra offline e chaves operacionais certificadas por ela.

Situação atual: a especificação funcional DCP-RF-R00 está consolidada e existe um protótipo de simulação lógica com 12 cenários. Ainda não há integração com o Nostr real nem auditoria de segurança. Este texto é um convite à construção, e a seção 13 lista os problemas que ainda precisam de gente.

## 1. O problema e a tese

As plataformas de delivery e de marketplace cobram uma comissão percentual sobre cada venda. Essa comissão mistura duas coisas de natureza diferente, e o DCP só ataca uma delas.

| Componente da comissão | Natureza | Efeito do DCP |
| --- | --- | --- |
| Aquisição de clientes, marketing, cupons | Custo real | Continua existindo; muda quem presta e como cobra |
| Despacho, roteirização, suporte, fraude | Custo real | Continua existindo; vira mercado concorrente |
| Arbitragem de disputas | Custo real | Continua existindo; vira mercado concorrente |
| Aprisionamento: clientes, reputação e histórico não saem da plataforma | Renda de posição | Reduzido pela portabilidade; o efeito de rede permanece |

O poder da plataforma não vem do software, que qualquer equipe consegue reproduzir. Vem de três ativos que ela retém: a **relação com o cliente**, a **reputação** do comerciante e do entregador e o **histórico** de transações. Quem sai perde os três. É isso que permite cobrar acima do custo.

### Tese

O DCP separa a infraestrutura comercial (identidade, reputação, linguagem de pedidos e contratos) dos serviços prestados sobre ela (aplicativos, logística, arbitragem, busca). A infraestrutura é comum e aberta. Os serviços são privados, lucrativos e substituíveis.

O critério de projeto é verificável. **Para cada componente, deve ser possível trocar de fornecedor sem perder clientes, reputação e histórico.** Um componente que não passa nesse teste é um ponto de captura e deve ser redesenhado.

### O produto é a linguagem

O SMTP não tem dono: Gmail, Outlook e qualquer servidor próprio trocam mensagens entre si. O DCP pretende fazer o mesmo pelas relações comerciais. Ele define a linguagem com que aplicativos independentes negociam, e cada aplicativo é só uma implementação dela.

### O limite da analogia com o Bitcoin

O Bitcoin dispensa intermediários porque tudo o que ele verifica é digital: uma assinatura é válida ou não é. O comércio depende de fatos do mundo físico que nenhum protocolo verifica sozinho. Por isso o DCP não promete eliminar a confiança. Promete **torná-la portável, verificável quando possível e contratável quando não**.

Esperamos que o comerciante tenha uma margem maior e que o consumidor e o entregador paguem e recebam de forma mais justa. O ganho, porém, vem da renda de posição eliminada, e não de custos que deixariam de existir. Ele será real, mas menor do que a comissão inteira.

## 2. Lições de tentativas anteriores

A ideia de comércio descentralizado não é nova. O DCP parte do que já foi tentado e procura corrigir as causas conhecidas de fracasso.

### OpenBazaar (2014–2021)

O OpenBazaar foi o marketplace descentralizado mais conhecido. Seu fundador relata que o software foi instalado mais de 250 mil vezes e que o aplicativo móvel passou de 100 mil downloads ([CoinDesk](https://www.coindesk.com/openbazaar-co-founder-explains-why-web-3s-answer-to-ebay-folded-its-tents)). Em 2020, o projeto anunciou que encerraria as operações por falta de crescimento e de adoção ([Decrypt](https://decrypt.co/43028/decentralized-marketplace-openbazaar-to-close-unless-community-donates)). A empresa desligou a infraestrutura em 15 de janeiro de 2021 ([Wikipedia](https://www.wikipedia.org/wiki/OpenBazaar)).

O ponto central é que a rede, descrita como descentralizada, dependia de nós de entrada, de uma carteira por API e de um serviço de cotação cambial, todos mantidos pela empresa OB1 ([anúncio do projeto](https://medium.com/@therealopenbazaar/openbazaar-needs-your-support-75fe7e117ad1)). Quando o dinheiro acabou, a descentralização acabou junto.

| Lição | Requisito correspondente no DCP |
| --- | --- |
| Dependência oculta do fundador | Nenhum serviço indispensável pode depender só do fundador; teste de desligamento como critério de aceitação |
| Partida a frio sem incentivo | Pilotos com densidade local; modelo econômico explícito para a camada de descoberta |
| Infraestrutura sem quem a pague | Cada camada tem um pagador identificado (seção 11) |
| Usabilidade inferior à alternativa centralizada | O primeiro aplicativo precisa ser escolhido pelo que faz, não pela filosofia |

### Marketplaces sobre Nostr (2023 em diante)

O ecossistema Nostr já tem marketplaces funcionando. O Shopstr é um marketplace de código aberto para comércio direto entre pessoas, sem plataforma central ([Umbrel](https://apps.umbrel.com/app/shopstr)). O Plebeian Market, também de código aberto, incentiva comunidades a rodarem suas próprias instâncias ([GitHub](https://www.github.com/PlebeianTech/plebeian-market)). O padrão de listagens está migrando do NIP-15 para o NIP-99, com Plebeian, Shopstr, Cypher e Conduit trabalhando juntos ([Plebeian](https://plebeianmarket.substack.com/p/plebeian-updates-282)).

Esses projetos resolvem catálogo, identidade e pagamento. **Não resolvem a logística em tempo real nem a comprovação de entrega**, que é justamente o ponto em que o delivery depende de um coordenador. O DCP não compete com eles: propõe a camada que falta, compatível com o NIP-99 para catálogos.

### Beckn e ONDC (2019 em diante)

O precedente mais próximo do DCP não vem do mundo cripto. O Beckn é um conjunto de especificações abertas (APIs, formatos de mensagem, arquitetura de referência) que permite a qualquer aplicativo compatível descobrir e contratar negócios locais ([ONDC no GitHub](https://github.com/ONDC-Official)). O fluxo do protocolo cobre descoberta, pedido, execução e pós-venda ([IIMB](https://digest.iimb.ac.in/?p=22376)). A ONDC, lançada em 2022 por iniciativa do governo da Índia, é uma rede de comércio aberta construída sobre o Beckn, em que comprador e vendedor não precisam usar o mesmo aplicativo ([IBM](https://www.ibm.com/think/topics/ondc), [PYMNTS](https://www.pymnts.com/cpi-posts/open-network-for-digital-commerce-the-multiverse-of-platforms/)).

Beckn e ONDC já demonstram, em escala real, que pedidos e logística podem ser interoperáveis entre aplicativos independentes. O DCP não reivindica originalidade nesse ponto. A diferença está no modelo de confiança e de governança:

| Característica | Beckn / ONDC | DCP |
| --- | --- | --- |
| Comércio interoperável entre aplicativos | Sim, em operação | Proposto |
| Admissão na rede | Inscrição de participantes num registro da rede | Qualquer chave criptográfica, sem admissão prévia |
| Identidade | Vinculada à inscrição no registro | Chave mestra do próprio participante |
| Contratos | Mensagens de API entre participantes inscritos (a analisar em detalhe) | Eventos assinados, verificáveis por terceiros |
| Reputação | A analisar | Portável, baseada em evidências assinadas |
| Fundamento | Infraestrutura pública digital | Soberania individual e resistência à captura |
| Experiência prática | Anos de operação | Nenhuma ainda |

O diferencial possível do DCP está na **combinação** de identidade criptográfica soberana, contratos verificáveis, reputação portável, interoperabilidade logística e ausência de autoridade de admissão. A experiência da ONDC com adoção, logística e resolução de disputas deve ser estudada antes da DCP-ECO-R00.

## 3. Fundamentos conceituais

Cinco ideias sustentam as decisões técnicas do DCP. Quem discordar de uma delas deve discordar aqui, antes de discutir o código.

### 3.1 Descentralização, desintermediação e coordenação

- **Descentralização** é distribuir o poder de decisão.
- **Desintermediação** é eliminar intermediários desnecessários.
- **Coordenação** é organizar com eficiência as relações entre os participantes.

São coisas independentes. O DCP descentraliza o poder sem abrir mão da coordenação, e admite intermediários especializados desde que nenhum deles controle o mercado. A liberdade está na capacidade de substituir qualquer prestador sem perder o acesso à rede.

### 3.2 Custos de transação

Ronald Coase mostrou em 1937 que empresas existem porque negociar tudo no mercado tem custo: buscar contraparte, negociar, fiscalizar, resolver conflitos. Uma plataforma de delivery é uma máquina de reduzir esses custos. Um protocolo só a substitui se reduzi-los ainda mais.

O DCP faz isso de duas formas. A primeira é a **padronização**: todos falam a mesma linguagem de pedido, frete e comprovante. A segunda são os **agentes configurados**: o entregador define antes o preço inicial, o valor por quilômetro, o raio de atendimento e a reputação mínima do contratante, e o aplicativo negocia por ele em segundos. O algoritmo trabalha para o participante, não para a plataforma.

### 3.3 O problema do oráculo

Nenhum protocolo consegue saber sozinho se uma pizza chegou fria ou se uma encomenda chegou avariada. O DCP não tenta resolver isso com criptografia. Ele organiza a resolução de conflitos em níveis, do mais barato ao mais caro:

| Nível | Mecanismo | Responsável |
| --- | --- | --- |
| 1 | Confirmação de recebimento | Consumidor |
| 2 | Negociação direta | Partes envolvidas |
| 3 | Compensação comercial | Comerciante ou entregador |
| 4 | Mediação independente | Árbitro contratado |
| 5 | Cobertura de prejuízos | Seguradora |
| 6 | Resolução jurídica | Instâncias competentes |

A criptografia cumpre um papel mais modesto e essencial: **produzir evidências que os níveis 4 a 6 consigam verificar**. Quem assinou o quê, quando, referente a qual contrato.

### 3.4 Logística não é dinheiro

No Bitcoin, um gasto duplo é uma perda irreversível, e por isso a rede exige garantias muito fortes. Mesmo assim, a finalidade é probabilística: o risco de reversão cai a cada confirmação. Na logística, um erro de coordenação tem custo limitado e se revela rápido no mundo físico: o entregador aparece ou não aparece, e o custo é uma corrida refeita.

O problema dos dois generais demonstra que nenhum protocolo com mensagens que podem se perder garante acordo absoluto entre duas partes. O DCP aceita isso e adota **consistência eventual com compensação previamente pactuada**: espera-se que as divergências sejam raras (a frequência real ainda será medida), e elas são detectáveis e têm preço conhecido.

### 3.5 Autoridade local por objeto

Cada estado do sistema tem um único dono natural. Os pedidos de um comerciante são coordenados por ele, a agenda de um entregador é controlada pelo entregador e o segredo de entrega pertence ao consumidor. Ninguém escreve no estado de outro.

Com um único escritor por estado, não é preciso consenso global, blockchain nem servidor central. A coordenação fica distribuída entre milhares de agentes econômicos, cada um com autoridade apenas sobre o que é seu.

## 4. Princípios de projeto e arquitetura

Dez premissas valem para qualquer componente do DCP. Uma proposta que viole alguma delas é recusada, por melhor que seja tecnicamente.

1. Nenhum servidor exclusivo do fundador pode ser indispensável.
2. Nenhuma empresa pode ser dona da identidade comercial dos participantes.
3. Nenhum aplicativo pode ter exclusividade sobre a rede.
4. O protocolo não estabelece comissão compulsória.
5. Os pagamentos admitem diferentes moedas e prestadores.
6. A reputação é portável.
7. Os dados comerciais e pessoais são protegidos.
8. Os operadores de infraestrutura são substituíveis.
9. A participação e a contratação de serviços são voluntárias.
10. O protocolo admite implementações independentes e bifurcação (fork).

A proteção real contra monopólios é a **liberdade efetiva de saída**, e não a promessa de que os fundadores nunca abusarão do próprio poder.

### Arquitetura em oito camadas

![Figura 1. Arquitetura do DCP em oito camadas; as camadas 04 e 05 são especificadas na R00.](figures/fig1-camadas-pt.svg)

As camadas de baixo formam a base comum: ninguém cobra pedágio para usá-las. As de cima são mercados em que empresas competem e lucram. A primeira revisão (R00) especifica as camadas 04 e 05 e trata as demais como interfaces, porque é ali que a combinação proposta ainda não foi demonstrada: coordenação comercial de operações físicas, com identidade soberana e contratos verificáveis, sem um registro ou coordenador central. Protocolos abertos de comércio já existem e são comparados na seção 2.

## 5. Identidade e autorização

No DCP, a identidade de cada participante é uma **chave mestra** que nunca opera no dia a dia. As operações são assinadas por **chaves operacionais** que a mestra certifica. Essa separação resolve ao mesmo tempo segurança, uso em vários dispositivos e boa parte do problema de recuperação.

### 5.1 Por que duas camadas

Quando a reputação está presa a uma chave, perder essa chave significa perder anos de histórico, e ter a chave roubada significa entregar o histórico a um golpista. Uma chave que assina centenas de pedidos por dia num celular de balcão está sempre exposta. Por isso o DCP mantém a identidade longe do uso diário:

| Chave | Onde fica | Para que serve | Se for perdida ou roubada |
| --- | --- | --- | --- |
| Mestra (identidade) | Offline, com cópia de segurança | Emitir e revogar certificados; ancorar a reputação | Recuperação da identidade (problema em aberto, 5.4) |
| Operacional | Celular, balcão, servidor, veículo | Assinar eventos DCP dentro do escopo autorizado | A mestra revoga o certificado; a reputação fica intacta |

O NIP-26, que fazia delegação de assinaturas no Nostr, está marcado como não recomendado. Por isso o DCP define sua própria autorização.

### 5.2 Certificado operacional

O certificado é um evento assinado pela chave mestra com os seguintes campos:

| Campo | Conteúdo |
| --- | --- |
| `identity_pubkey` | Chave mestra (identidade comercial) |
| `operational_pubkey` | Chave autorizada |
| `role` | Papel: comerciante, entregador, operador logístico, consumidor, árbitro |
| `scope` | Tipos de evento autorizados e, se for o caso, transações específicas |
| `not_before`, `not_after` | Período de validade |
| `serial`, `version` | Identificação e versão do formato |

Cada evento DCP inclui um `authorization_id` que aponta para o certificado. Para verificar um evento, o cliente confere a assinatura da chave operacional, a validade do certificado, se o evento está dentro do escopo e se o certificado não foi revogado. Um balconista pode receber uma chave que só confirma pedidos e retiradas, sem poder emitir reembolsos.

### 5.3 Revogação

A revogação é um evento público assinado pela mestra. Ela identifica o certificado e a data de início, sem nenhum dado de pedidos. Uma revogação não invalida automaticamente evidências anteriores a ela: um contrato assinado na semana passada continua válido. Quando há conflito de datas ou o cliente não tem uma consulta recente de revogações, o caso segue para reconciliação.

Uma chave roubada pode assinar eventos com data anterior à revogação, porque o `created_at` é declarado pelo próprio emissor. Por isso a data declarada não decide nada sozinha. Cada parte registra o instante em que recebeu o evento, e um evento recebido depois de a revogação ter sido publicada não vale como evidência, seja qual for sua data. Dispositivos que ficaram desconectados guardam os eventos pendentes, e esses eventos só produzem efeito depois de conferidos contra as revogações mais recentes.

### 5.4 Recuperação da chave mestra (em aberto)

Este é o problema mais importante ainda sem solução. A recuperação precisa estar resolvida antes do primeiro piloto com dinheiro real. Os caminhos candidatos são:

- **Pré-rotação:** a identidade publica desde o início o hash da próxima chave mestra, que fica guardada num local separado. Quem roubar a chave atual não consegue rotacionar a identidade. A abordagem vem do KERI (Key Event Receipt Infrastructure).
- **Guardiões:** um conjunto de pessoas ou instituições de confiança (por exemplo, 3 de 5) assina juntas a migração para uma nova chave.
- **Divisão do segredo:** a chave é dividida pelo esquema de Shamir entre dispositivos ou pessoas.

O requisito para qualquer solução é que a recuperação seja **verificável por qualquer cliente**, sem depender de servidor central, e que a reputação acompanhe a identidade recuperada.

## 6. Comunicação, evidência e grafo de eventos

O DCP não cria uma rede de comunicação própria. Ele usa o Nostr: eventos JSON assinados com Schnorr (BIP-340), publicados em relays independentes que qualquer pessoa pode operar. Do Nostr, o DCP herda a estrutura dos eventos (NIP-01), a criptografia (NIP-44), o envelope privado (NIP-59) e as listagens de produtos (NIP-99).

### 6.1 O conflito entre privacidade e prova

O NIP-59 (gift wrap) protege mensagens privadas em três camadas: um envelope externo assinado por uma chave descartável, um selo assinado pelo remetente com o conteúdo cifrado e, dentro dele, um *rumor*. O rumor **não é assinado de propósito**: se a mensagem vazar, ninguém consegue provar quem a escreveu.

Isso é ótimo para uma conversa e péssimo para um contrato. Se um aceite de frete trafegasse como rumor, o comerciante não conseguiria provar a um árbitro que o entregador aceitou a corrida. Revelar o selo também não resolve, porque exigiria expor a chave de conversa entre as duas partes e, com ela, todo o histórico entre elas.

### 6.2 A solução: evento assinado dentro do rumor

Todo evento DCP que altera estado ou pode servir de evidência é um **evento Nostr completo e assinado pela chave operacional do emissor**. Esse evento vai dentro do rumor:

1. Evento DCP assinado (`id`, `pubkey`, `created_at`, `kind`, `tags`, `content`, `sig`): é a evidência.
2. Rumor não assinado (NIP-59): carrega o evento como conteúdo.
3. Selo (kind 13): cifrado para o destinatário.
4. Gift wrap (kind 1059): chave descartável, que protege os metadados no trânsito. É criado um por destinatário.

O envelope protege a privacidade no trânsito. O conteúdo continua verificável: qualquer das partes pode entregar o evento assinado a um árbitro, que confere a assinatura sem acesso a nenhuma chave de comunicação. Para consultas de frete em tempo real que não precisam ser recuperadas depois, o DCP admite o kind 21059 (efêmero). Contratos, aceites e comprovantes exigem persistência.

A assinatura prova **autoria e integridade**. Não prova a identidade civil de quem assinou nem a verdade do que foi declarado sobre o mundo físico. O `created_at` é declarado pelo próprio emissor e não vale como carimbo de tempo independente.

### 6.3 Grafo acíclico de eventos (DAG)

Uma cadeia linear por pedido se bifurca quando duas partes emitem eventos ao mesmo tempo. Por exemplo, o pagamento é confirmado enquanto o entregador aceita a corrida. Por isso o DCP organiza os eventos de cada transação como um **grafo direcionado acíclico**, no modelo do Git:

- `transaction_id`: identifica a operação comercial.
- `parents`: lista com os IDs dos eventos dos quais este depende causalmente (os eventos assinados internos, nunca os gift wraps).
- `sequence`: contador crescente por chave operacional dentro da transação.
- `expires_at`: prazo absoluto para ações temporárias.

```json
{
  "protocol": "DCP",
  "version": "0.1",
  "event_type": "logistics_commit",
  "transaction_id": "9f2c…e41a",
  "parents": ["<id da 007B>", "<id do evento anterior do emissor>"],
  "sequence": 4,
  "assignment_epoch": 1,
  "authorization_id": "<id do certificado operacional>",
  "expires_at": null
}
```

O exemplo é ilustrativo. O esquema normativo será definido na DCP-API-R00. Emissor e data não se repetem no conteúdo, porque já estão no evento Nostr assinado.

O ID e a assinatura de cada evento seguem exatamente a serialização do NIP-01. Qualquer hash que o DCP calcule sobre objetos JSON fora desse envelope usará a canonização JCS (RFC 8785), para que implementações em linguagens diferentes obtenham os mesmos bytes. O tempo segue duas políticas distintas. A validade de certificados, que dura dias ou meses, é verificada em horário absoluto com uma tolerância de relógio fixada na DCP-API-R00 (proposta inicial: ±120 segundos). Os prazos logísticos curtos, de 15 a 30 segundos, não comparam relógios entre dispositivos: cada parte mede o prazo no próprio relógio, a partir do instante em que recebeu a mensagem. Uma tolerância de dois minutos aplicada a uma reserva de quinze segundos a tornaria inútil.

### 6.4 Regras de processamento

- **Duplicata:** um evento com ID já conhecido é ignorado, sem efeito adicional (idempotência).
- **Dependência ausente:** o evento fica num buffer limitado, e o cliente pede os eventos faltantes por canal privado. Nunca se consulta publicamente por identificadores comerciais.
- **Rejeição:** assinatura inválida, papel não autorizado, referência a outra transação, ciclo ou transição de estado inválida.
- **Conflito:** dois eventos assinados incompatíveis são **preservados como evidência**. O cliente nunca escolhe o vencedor pelo relógio.
- **Ordem:** não existe ordem total por `created_at`. O grafo dá uma ordem causal parcial, que é a única honesta num sistema distribuído.

O grafo detecta inconsistências, mas não impede que um participante malicioso omita eventos ou mantenha dois históricos diferentes. Contra isso, a defesa é a evidência assinada nas mãos da contraparte.

## 7. Máquinas de estado e contratação logística

Cada transação tem três máquinas de estado independentes. Assim, a preparação da mercadoria, o pagamento e a contratação do entregador podem acontecer ao mesmo tempo, sem uma sequência rígida onde não há dependência real.

- **Comercial:** SOLICITADO → CONFIRMADO → EM\_PREPARO → PRONTO → CONCLUÍDO. Saídas alternativas: REJEITADO, EXPIRADO, CANCELADO.
- **Logística:** NÃO\_ATRIBUÍDO → CONSULTA → RESERVA → PREPARADO\_PARA\_COMMIT → COMMIT\_PENDENTE\_ACK → CONTRATADO → RETIRADO → ENTREGUE. Estados adicionais: INCERTO, CANCELADO, INCIDENTE.
- **Financeira:** PENDENTE → CONFIRMADO → LIQUIDADO. Estados adicionais: FALHA, REEMBOLSO\_PENDENTE, REEMBOLSADO.

Uma disputa é um fluxo complementar: registra fatos novos sem apagar os anteriores.

### 7.1 Contratação bilateral

O problema é duplo. Um pedido não pode ter dois entregadores, e um entregador não pode aceitar duas corridas incompatíveis. A assinatura do comerciante resolve só o primeiro. O DCP usa um *commit* em duas fases, com o comerciante como coordenador e o entregador como dono da própria agenda:

![Figura 2. Contratação bilateral: 007A a 007D e retirada no balcão.](figures/fig2-contratacao-pt.svg)

| Evento | Emissor | Regra |
| --- | --- | --- |
| 007A Reserva | Comerciante | Escolhe uma proposta; abre a geração (`assignment_epoch`) e define o prazo de resposta |
| 007B Disponibilidade | Entregador | Grava a reserva de capacidade de forma durável e informa o prazo de commit em segundos, medido no próprio relógio |
| 007C Commit | Comerciante | Fecha o contrato antes do prazo e envia os dados privados necessários (endereço, contato) só ao escolhido |
| 007D Confirmação | Entregador | Grava o compromisso e confirma com assinatura; reenvia de forma idempotente |

### 7.2 Regras para a incerteza

- **007C atrasada:** se o entregador não receber a 007C dentro do prazo de commit, contado no relógio dele a partir do envio da 007B, a reserva expira para ele. O comerciante recebe a 007B com algum atraso de rede e por isso trabalha com uma margem de segurança. Uma 007C que chegue depois não cria compromisso.
- **007D perdida:** o comerciante entra em INCERTO, consulta e reenvia. Ele não presume aceite só porque a mensagem foi publicada num relay.
- **Resolução física:** o entregador tem a 007D assinada no celular e pode apresentá-la por QR no balcão. A incerteza se resolve no ponto de custódia, sem depender de relay.
- **Recontratação:** depois da janela de reconciliação, o comerciante pode invalidar a geração e abrir a geração n+1, desde que a mercadoria não tenha sido retirada. O balcão só libera a mercadoria para a geração vigente.
- **Quem cria a incerteza paga por ela:** se o comerciante invalidar uma geração cujo entregador recebeu uma 007C válida e já se deslocou de boa-fé, deve a compensação de deslocamento pactuada na proposta, salvo falta comprovada do entregador.
- **Mercadoria já retirada:** abre-se um incidente antes de qualquer recontratação.

### 7.3 O que se garante e o que não se garante

Para clientes que seguem a especificação, a meta é que não haja **liberação física duplicada** de mercadoria, que é o erro de fato caro. O DCP não promete atomicidade distribuída: numa partição de rede, as partes podem ter visões diferentes por algum tempo. Um participante mal-intencionado pode assinar dois contratos conflitantes. Nesse caso, as duas assinaturas viram evidência contra ele.

### 7.4 Carga genérica

O protocolo não foi pensado só para comida. A solicitação de frete descreve qualquer carga, de uma pizza a um palete de mercadorias:

```json
{
  "event_type": "delivery_request",
  "pickup_region": "geohash5_A",
  "delivery_region": "geohash5_B",
  "estimated_distance_m": 3800,
  "cargo": {
    "packages": 4,
    "gross_weight_kg": 100,
    "dimensions_cm": [30, 30, 40],
    "fragile": false,
    "handling": ["nao_empilhar_acima_de_3"],
    "hazard_class": null,
    "temperature": null,
    "helper_required": true
  },
  "delivery_window": ["2026-12-11T13:00:00-03:00", "2026-12-11T17:00:00-03:00"],
  "suggested_price": { "currency": "BRL", "amount_minor": 4500 },
  "expires_at": "2026-12-11T10:05:00-03:00"
}
```

As regiões usam geohash de baixa precisão (5 caracteres equivalem a cerca de 5 km). Endereços exatos só trafegam na 007C, cifrados e enviados apenas ao entregador contratado. Os valores do exemplo são ilustrativos.

## 8. Comprovante de entrega

O comprovante do DCP prova uma coisa precisa: **a chave autorizada do consumidor participou da entrega**. Ele combina um segredo que só o consumidor conhece com uma autorização assinada por ele. Comerciante e entregador, mesmo agindo juntos, não conseguem fabricar esse comprovante.

A prova é sobre a chave, não sobre a pessoa física. Se alguém usar o celular do consumidor, a prova mostra o uso da chave dele, assim como uma senha correta mostra o uso da senha, e não quem a digitou.

### 8.1 Construção

1. **No pedido (003):** o aplicativo do consumidor gera um segredo s de 256 bits com um gerador criptograficamente seguro. Apenas o compromisso C vai junto com o pedido:

$$
C = \mathrm{SHA256}(\texttt{"DCP-DELIVERY-v1"} \parallel \texttt{0x00} \parallel \mathit{transaction\_id} \parallel s)
$$

2. **Até a entrega:** s fica só no dispositivo do consumidor. Uma recontratação não exige segredo novo, porque o compromisso depende apenas da transação.
3. **Na entrega:** o consumidor mostra um QR com s e uma **autorização de recebimento** assinada por sua chave operacional, vinculada à transação, à geração vigente e à 007C.
4. **Registro (010):** o entregador emite o evento de entrega assinado, com s e a autorização do consumidor. Qualquer verificador recalcula C, confere as duas assinaturas e confirma que a geração é a vigente.

O separador de domínio (`DCP-DELIVERY-v1` seguido de um byte zero) impede que o mesmo hash seja reaproveitado em outro contexto. O `transaction_id` impede que uma prova seja reutilizada em outro pedido.

### 8.2 Propriedades

| Ataque | Resultado |
| --- | --- |
| Comerciante e entregador forjam a entrega sem o consumidor | Falha: nenhum dos dois conhece s nem a chave do consumidor |
| Reaproveitar o comprovante de outro pedido | Falha: C e a autorização estão presos ao `transaction_id` |
| Entregador de uma geração invalidada apresenta o comprovante | Falha: a autorização referencia a geração vigente e a 007C |
| Consumidor recebe e se recusa a mostrar o QR | Não se resolve por criptografia: vira disputa, com tentativa de entrega registrada |
| Segredo vaza antes da entrega | Abre-se incidente; a prova não é reutilizada |

### 8.3 Modo PIN

Quando não há câmera ou o consumidor não usa o aplicativo, um PIN curto serve de alternativa. Um PIN de 4 ou 6 dígitos tem de 10 mil a 1 milhão de combinações: se o hash dele fosse publicado, qualquer pessoa testaria todas em menos de um segundo. Por isso o PIN **nunca é verificado por hash público**. Um verificador privado o confere, com limite de tentativas, expiração e uso único. Um comprovante por PIN é mais fraco que o comprovante por QR e fica marcado como tal.

### 8.4 O limite do comprovante

O comprovante prova que o consumidor participou do recebimento. Não prova que a pizza estava quente nem que a encomenda chegou intacta. Divergências sobre o estado da mercadoria seguem para os níveis de resolução de conflitos da seção 3.3.

### 8.5 Extensão futura: pagamento condicionado à entrega

Na Lightning, uma HODL invoice trava o pagamento até que o recebedor apresente a pré-imagem de 32 bytes cujo SHA-256 corresponde ao hash da fatura. Isso permite, mais adiante, condicionar a liquidação à entrega.

O DCP exige que a **pré-imagem financeira seja aleatória e independente do segredo de entrega**. Derivar uma do outro por uma função pública não protege nada: qualquer pessoa que conheça s, como um árbitro que recebeu a evidência, calcularia a pré-imagem. Revelar uma evidência comercial nunca pode liberar dinheiro automaticamente. A coordenação entre os dois segredos, os prazos dos HTLCs, a liquidez e o cancelamento serão especificados antes de qualquer uso com fundos reais. O protótipo usa somente valores simulados.

## 9. Pagamentos e reputação

O DCP é neutro quanto à moeda e quanto ao cálculo da reputação. O protocolo define como registrar fatos verificáveis. Quem decide como pagar e em quem confiar são os participantes.

### 9.1 Pagamentos por adaptadores

Cada meio de pagamento entra por um adaptador independente. O protocolo distingue duas coisas que costumam ser confundidas: a **declaração** de pagamento ("paguei", dita por uma das partes) e a **confirmação** por uma fonte autorizada (o banco, o provedor Pix, o nó Lightning do recebedor).

| Meio | Papel no DCP | Observações |
| --- | --- | --- |
| Pix | Piloto inicial | Já é pagamento direto e de baixo custo no Brasil; a confirmação vem do provedor do recebedor |
| Bitcoin e Lightning | Segunda etapa | Autocustódia; permite pagamento condicionado à entrega (seção 8.5) |
| Stablecoins | Previsto, nunca obrigatório | Dependem do emissor, das reservas e da liquidez; não equivalem à soberania da autocustódia de BTC |
| Outros | Por adaptador | Cartão, boleto ou dinheiro na entrega, conforme o negócio |

Uma regra vale para todos os adaptadores: **nenhuma cobrança é repetida após um timeout sem antes consultar o estado financeiro**. Pagamento e reembolso são fluxos separados, cada um com seu próprio registro.

### 9.2 Reputação como fato verificável

No DCP, uma avaliação só vale se estiver **vinculada a uma transação registrada**, com contrato, comprovante e as assinaturas das partes. Isso elimina de saída a avaliação de quem nunca comprou.

Isso inclui as transações que não terminaram bem. Cancelamentos, descumprimentos, fraudes comprovadas e disputas resolvidas também geram evidências assinadas e entram no histórico. Uma reputação que só registrasse sucessos esconderia justamente o que o consumidor mais precisa saber.

O protocolo não define uma nota oficial. Ele publica fatos, e cada aplicativo, ou o próprio consumidor, escolhe o algoritmo que transforma esses fatos em confiança. Um consumidor cauteloso pode exigir 2 anos de histórico; outro pode aceitar um estabelecimento novo com garantia depositada. Cada um define a própria tolerância ao risco.

### 9.3 Ataques à reputação

Quando a reputação passa a valer dinheiro, ela vira alvo. O DCP parte desse pressuposto:

| Ataque | Como funciona | Defesas no DCP |
| --- | --- | --- |
| Sybil | Criar identidades grátis para escapar de um histórico ruim | Identidade nova começa sem valor; tempo, volume verificado e garantias custam a ser acumulados |
| Golpe de saída | Construir anos de reputação e aplicar um golpe grande de uma vez | Limites de exposição por transação; pagamento condicionado; garantias voluntárias |
| Venda de identidade antiga | Comprar uma chave com histórico | Mudanças bruscas de padrão (região, ticket, categoria) visíveis aos algoritmos de confiança |
| Conluio | Transações falsas entre contas do mesmo dono para gerar avaliações | Peso pela diversidade de contrapartes; transações circulares descontadas |
| Inflação de notas | Todos dão nota máxima por reciprocidade | Fatos objetivos (conclusão, prazo, disputas) pesam mais que notas subjetivas |
| Perda ou roubo da chave | Fim do histórico ou captura dele por terceiros | Chave mestra offline e certificados revogáveis (seção 5) |

Nenhuma dessas defesas é perfeita, e as provas criptográficas não demonstram sozinhas a ausência de conluio. O objetivo é tornar a fraude **mais cara do que a honestidade**, não impossível.

## 10. Privacidade, LGPD e modelo de ameaças

Um relay Nostr é um servidor de terceiros que replica dados sem prazo de exclusão garantido. Por isso, a regra do DCP é publicar o mínimo: **dado pessoal ou comercial sensível nunca vai para evento público**, nem cifrado com prazo de expiração.

### 10.1 Classes de dados

| Classe | Exemplos | Onde trafega | Onde fica guardado |
| --- | --- | --- | --- |
| Público | Perfil comercial, catálogo, certificados e revogações, agregados de reputação | Eventos abertos | Relays |
| Privado entre as partes | Pedido, endereço, telefone, contrato, comprovante | Gift wrap (NIP-44 e NIP-59), só para os destinatários | Registro local cifrado de cada parte |
| Secreto | Segredo de entrega, pré-imagem financeira, chaves privadas | Nunca trafega antes do momento de uso | Dispositivo do dono |

### 10.2 Tensões conhecidas

- **Reputação verificável e privacidade.** Uma evidência assinada mostra quem comprou o quê, de quem e quando. O DCP publica só agregados e compromissos e mantém o conteúdo privado. A exportação de evidências para um árbitro é seletiva. Técnicas de divulgação seletiva e provas de conhecimento zero ficam como linha de pesquisa.
- **LGPD e replicação.** A LGPD prevê o direito à eliminação de dados pessoais. Um dado replicado em relays independentes praticamente não pode ser apagado. A única resposta robusta é não publicar dado pessoal. O NIP-40 indica quando um evento perde a validade, mas não garante que ele seja eliminado, e por isso não é usado como mecanismo de privacidade.
- **Inteligência comercial.** Ofertas de frete públicas revelariam o volume de vendas e os horários de cada comerciante para qualquer concorrente. As ofertas usam região de baixa precisão, identificador temporário em vez do `order_id` real e, quando possível, são enviadas cifradas a operadores previamente autorizados.
- **Metadados.** O gift wrap reduz a exposição, mas não dá anonimato: endereço IP, padrões de tráfego e escolha de relays ainda revelam informação. O relay que guarda a caixa de entrada de alguém sabe quem está recebendo mensagens, e uma mesma conexão usada para publicar o perfil e buscar mensagens privadas facilita a correlação. A DCP-API-R00 recomendará relays de caixa de entrada dedicados e conexões separadas para o tráfego público e o privado. Isso reduz a correlação, mas não a elimina; quem precisar de mais proteção deve usar uma rede de anonimização como o Tor.

### 10.3 Modelo de ameaças (versão inicial)

| Adversário | Objetivo | Mitigação | Risco residual |
| --- | --- | --- | --- |
| Relay malicioso | Censurar, atrasar ou omitir eventos | Mínimo de 3 relays independentes; reenvio; grafo detecta lacunas | Atraso; queda simultânea ou censura coordenada dos relays usados continuam possíveis |
| Relay curioso | Mapear quem negocia com quem | Gift wrap com chave descartável; nada sensível em evento público | Análise de tráfego |
| Comerciante desonesto | Negar uma contratação ou cobrar sem entregar | 007D e comprovante assinados nas mãos da contraparte | Disputa nos níveis 4 a 6 |
| Entregador desonesto | Ficar com a mercadoria ou forjar a entrega | Custódia por geração; comprovante exige o consumidor | Perda física; seguro |
| Consumidor desonesto | Receber e negar o recebimento | Registro de tentativa; pagamento condicionado (futuro) | Disputa |
| Ladrão de dispositivo | Assinar em nome do dono | Chave operacional com escopo; revogação pela mestra | Janela até a revogação |
| Concorrente | Inferir vendas do comerciante | Ofertas cifradas ou imprecisas | Agregados visíveis |
| Fraudador de reputação | Inflar ou destruir reputações | Avaliação presa à transação; algoritmos do cliente (seção 9.3) | Conluio sofisticado |

O modelo será ampliado no documento DCP-SEC-R00, com medições reais do protótipo. Revisões de segurança independentes são o tipo de contribuição mais valioso nesta fase.

## 11. Modelo econômico por camada

O protocolo cobra 0% e não tem tesouraria, token nem taxa obrigatória. Isso não significa que tudo seja de graça: cada camada tem custos reais e precisa de alguém identificado para pagá-los. Foi a falta dessa definição que derrubou o OpenBazaar.

| Camada | Custo real | Quem paga | Modelos possíveis |
| --- | --- | --- | --- |
| 01 Monetária | Tarifas e liquidez | Quem transaciona | Tarifa do provedor escolhido |
| 02 Comunicação (relays) | Servidores, banda, armazenamento | Comerciantes e operadores | Mensalidade, micropagamento por acesso (L402 na Lightning), relay próprio, relay de associação comercial |
| 03 Reputação | Indexação e cálculo | Aplicativos e indexadores | Incluído no aplicativo ou serviço pago de verificação |
| 04/05 Protocolo | Especificação, auditoria, implementações de referência | Ecossistema | Patrocínio, bolsas, empresas que vivem dos serviços |
| 05 Despacho | Algoritmo, suporte, frota | Comerciante que contrata o frete | Preço do frete; cooperativas de entregadores operando o próprio despacho |
| 06 Serviços | Arbitragem, seguro, hospedagem | Quem contrata | Taxa por caso, apólice, mensalidade |
| 07 Aplicativos | Desenvolvimento e manutenção | Comerciantes ou consumidores | Assinatura, licença, plano gratuito com recursos pagos |
| 08 Descoberta | Marketing e aquisição de clientes | **Em aberto** | Ver 11.2 |

### 11.1 Ordem de grandeza da infraestrutura

Como ilustração, uma mensalidade hipotética de R$ 49 por estabelecimento, paga diretamente ao operador escolhido, geraria R$ 49 mil por mês de receita bruta com 1.000 lojas e R$ 490 mil por mês com 10.000. É receita dos operadores, distribuída entre vários deles, e não lucro. A diferença estrutural está em outro ponto: **o custo da infraestrutura acompanha o volume de operações (mensagens, armazenamento, consultas), e não o valor das vendas**. Um pedido de R$ 40 e um de R$ 4.000 custam praticamente o mesmo para transmitir, enquanto uma comissão percentual cobra cem vezes mais do segundo.

Há também uma condição: a mensalidade precisa ser paga a operadores que o lojista escolhe e pode trocar. Se um único ente cobrar de todos, ele passa a ser a plataforma.

### 11.2 O problema da demanda

Esta é a maior lacuna econômica do projeto. Boa parte da comissão das plataformas paga a **geração de demanda**: marketing, cupons e a posição do aplicativo na tela do celular. Se o aplicativo dominante do DCP se financiar com anúncios e destaques pagos, ele tende a se tornar o novo intermediário indispensável, só que sobre um protocolo aberto. A portabilidade limita esse poder, mas não o elimina.

Caminhos em estudo:

- Associações comerciais locais que mantêm um aplicativo e um relay comuns para a cidade.
- Indexadores concorrentes pagos pelos comerciantes, com regras de ordenação públicas e destaques pagos sempre identificados.
- Assinatura do consumidor, como alternativa a anúncios.
- Canais próprios do comerciante (QR na loja, WhatsApp, redes sociais) apontando para a identidade DCP dele. Nesse caso o cliente é do comerciante desde o primeiro pedido.

Nenhum desses caminhos está validado. O documento DCP-ECO-R00 tratará o tema com dados dos pilotos.

## 12. Validação, situação atual e roteiro

O DCP está na fase de hipótese de engenharia estruturada. Existe uma especificação e uma simulação, mas nada ainda foi provado em rede real. O teste decisivo do projeto é simples de enunciar:

> Após anos de funcionamento, desligamos todos os servidores dos fundadores, o aplicativo original, o indexador original e os serviços logísticos e financeiros originais. Se os participantes conseguirem migrar para serviços independentes e continuar negociando, o DCP cumpriu sua promessa. Se a rede parar, criamos apenas mais um marketplace centralizado com componentes de código aberto.

### 12.1 Situação em 10/12/2026

| Componente | Situação |
| --- | --- |
| Princípios e arquitetura em oito camadas | Definidos |
| Especificação funcional DCP-RF-R00 | Consolidada; candidata a linha de base |
| Protótipo de simulação lógica | Executado: 12 cenários aprovados (contratação completa, perda da 007C e da 007D, mensagens duplicadas e fora de ordem, reinício das partes, disputa pelo mesmo entregador, geração invalidada, entrega sem assinatura do consumidor, segredo adulterado, retirada duplicada) |
| Limitações do protótipo | Assinaturas Ed25519 em vez de Schnorr/BIP-340; três filas simulando relays; sem pagamentos, certificados, cifragem em trânsito ou concorrência real |
| Especificação de eventos DCP-API-R00 | Próxima etapa |
| Integração com Nostr real e testes em rede | Pendente |
| Identidade, delegação e recuperação de chaves | Pendente |
| Auditoria de segurança | Pendente |
| Pilotos comerciais | Pendentes |

### 12.2 Critérios de aceitação

- Dois comerciantes disputando o mesmo entregador no mesmo instante: nenhuma duplicidade incompatível entre clientes que seguem a especificação.
- Perda de cada mensagem da contratação, uma de cada vez; duplicação, atraso, inversão de ordem e reinício de cada parte: o estado é recuperado sem liberação física duplicada.
- Comerciante e entregador, sem a autorização do consumidor, não conseguem produzir um 010 válido. Testes com segredo falso, assinatura adulterada, replay e geração errada.
- Um árbitro verifica a evidência exportada sem nenhuma chave de comunicação.
- Nenhum endereço, telefone, segredo de entrega ou conteúdo privado aparece nos relays públicos.
- A 007D apresentada no balcão é aceita mesmo com os relays fora do ar; a de uma geração invalidada é recusada.
- Latências medidas em P50, P95 e P99. As metas iniciais (3 s para o pedido, 15 s para as propostas, 30 s para a contratação) são hipóteses a confirmar.
- No mínimo 3 relays independentes e 2 aplicativos interoperáveis.
- O segundo aplicativo é escrito por outra equipe **usando apenas a especificação pública**. Se for preciso perguntar algo ao primeiro desenvolvedor, a especificação está incompleta.
- Teste de desligamento da infraestrutura do fundador, com migração de catálogo, identidade e reputação entre aplicativos.

### 12.3 Roteiro

1. DCP-RF-R00 aprovada como linha de base.
2. DCP-API-R00: esquemas JSON normativos, codificação canônica, certificados e vetores de teste.
3. Protótipo sobre Nostr real, com três relays independentes e injeção de falhas, sem dinheiro real.
4. DCP-SEC-R00 e DCP-QA-R00, com as medições do protótipo.
5. Segunda implementação independente.
6. DCP-ECO-R00 e plano de MVP, incluindo descoberta e demanda.
7. Piloto de comércio local com entrega agendada, numa comunidade experimental. Ele valida catálogo, pedido, pagamento, comprovante e reputação.
8. Piloto separado com restaurantes e uma cooperativa de entregadores, para validar o despacho em tempo real.
9. Submissão das partes estáveis como propostas de NIP.

### 12.4 Governança

Até que exista um processo público definido, os fundadores atuam como editores provisórios da especificação, com decisões, versões e discussões abertas. O código e a especificação podem ser bifurcados a qualquer momento. Submeter uma NIP não garante sua aceitação pela comunidade Nostr nem transfere automaticamente a governança. O nome DCP é provisório.

## 13. Problemas em aberto e como contribuir

O DCP não será construído por uma empresa. Será construído, ou não, por quem resolver os problemas abaixo. Cada um deles é um projeto com começo, meio e fim, e está associado a um tipo de competência.

| Problema | O que falta | Perfil procurado |
| --- | --- | --- |
| Recuperação da chave mestra | Esquema verificável por qualquer cliente (pré-rotação, guardiões ou Shamir) que preserve a reputação | Criptografia aplicada |
| Certificados operacionais | Codificação canônica, distribuição e frescor das revogações | Protocolos, Nostr |
| Esquemas da DCP-API-R00 | JSON Schema, kinds experimentais, vetores de teste | Engenharia de software |
| Relógios e prazos | Tolerância a relógios divergentes; o que um prazo significa sem carimbo de tempo confiável | Sistemas distribuídos |
| Verificador privado de PIN | Quem verifica, como limitar tentativas em vários dispositivos | Segurança |
| Pagamento condicionado | Integração com HODL invoices: prazos de HTLC, liquidez, cancelamento, arbitragem | Lightning |
| Reputação resistente a conluio | Algoritmos de confiança que o cliente executa sobre fatos verificáveis | Ciência de dados, teoria dos jogos |
| Privacidade da reputação | Divulgação seletiva e provas de conhecimento zero sobre o histórico | Criptografia |
| Despacho em tempo real | Agrupamento e redistribuição de corridas dentro de cada operador | Pesquisa operacional |
| Demanda e descoberta | Modelo que financie a aquisição de clientes sem recriar um intermediário indispensável | Economia, produto |
| Conformidade no Brasil | Nota fiscal, Código de Defesa do Consumidor, LGPD, relação com entregadores autônomos | Direito |
| Experiência de uso | Um aplicativo que alguém escolheria pelo que ele faz, não pela filosofia | Design, mobile |

Quatro questões de implementação já estão registradas para a DCP-API-R00:

- **Frescor das revogações.** Publicar uma revogação não estabelece um instante global em que todas as contrapartes passaram a conhecê-la. É preciso definir quantas fontes consultar e qual idade máxima de consulta aceitar antes de uma operação de risco.
- **Geração vigente sem conexão.** No balcão, a geração vigente está no registro do próprio comerciante. O aplicativo do consumidor, porém, não tem como saber, sem conexão, se surgiu uma geração mais nova do que a do entregador à sua porta.
- **Avaliação sem a assinatura da outra parte.** Quem age de má-fé não pode bloquear uma avaliação negativa apenas recusando-se a assinar o comprovante final. Relatos unilaterais de falha precisam ser aceitos, acompanhados das evidências disponíveis e abertos a contestação.
- **Políticas de tempo.** Os valores concretos das duas políticas da seção 6.3 ainda dependem das medições do protótipo.

### Formas de participar

- **Revisar a especificação.** Toda falha encontrada agora custa muito menos do que depois do primeiro piloto. A falha mais grave identificada até aqui (a ausência de assinatura dentro do rumor NIP-59) apareceu exatamente numa revisão.
- **Escrever a segunda implementação.** Usando apenas a especificação, em outra linguagem, sem olhar o código da primeira.
- **Operar um relay.** Associações comerciais, cooperativas e empresas de hospedagem podem ser os primeiros operadores independentes.
- **Participar de um piloto.** Comerciantes, cooperativas de entregadores e consumidores de uma mesma cidade, para que haja densidade.
- **Atacar o protocolo.** Pesquisadores de segurança são bem-vindos para quebrar o que foi especificado. Uma quebra documentada é uma contribuição.

A especificação, o protótipo e o canal de discussão ficam no repositório público do projeto, divulgado junto com esta publicação.

**O protocolo deverá pertencer a quem o utiliza, não a quem o desenvolveu.** Essa é a diretriz que orienta todas as decisões deste documento, e é por ela que este projeto deve ser cobrado.

## 14. Licenças e renúncia de autoridade

A possibilidade de bifurcação só é real se estiver escrita numa licença. As licenças abaixo estão em vigor a partir desta revisão e permitem uso comercial livre e implementações independentes.

| Material | Licença | Efeito |
| --- | --- | --- |
| Este paper | CC BY 4.0 | Livre reprodução e adaptação, com citação da fonte |
| Especificação técnica | CC0 1.0 | Domínio público: qualquer pessoa implementa sem pedir nada |
| Código de referência | MIT | Uso, modificação e uso comercial livres |
| Uso do protocolo | Sem royalties | Nenhuma taxa a quem quer que seja por implementar ou usar o DCP |

O autor declara que não reivindica patente, royalty, direito de veto nem autoridade permanente sobre o protocolo, sua especificação ou as redes que vierem a usá-lo.

## Declaração final

Não reivindico autoridade sobre esta rede. Não reivindico participação compulsória nas riquezas que ela venha a produzir. Não reivindico o direito de decidir quem poderá utilizá-la, modificá-la ou substituí-la.

O DCP não foi concebido para construir um império econômico. Foi concebido para tornar mais difícil a construção de impérios que dependem de manter pessoas aprisionadas.

Se o protocolo prosperar, que prospere pela adesão voluntária de seus participantes. Se fracassar, que suas ideias sejam livremente aproveitadas por quem desenvolver soluções melhores. E se um dia seu fundador se tornar indispensável, o projeto terá fracassado em seu propósito fundamental.

O Bitcoin descentralizou a transferência de valor. O DCP propõe descentralizar as relações comerciais que geram esse valor.

**Commerce without masters.**

— M. Lesouz, dezembro de 2026

## Sobre esta edição

| Item | Valor |
| --- | --- |
| Documento | DCP-WP-R02, Genesis Paper |
| Situação | Proposta experimental aberta à colaboração; especificação não implementada em rede real nem auditada |
| Autoria | M. Lesouz |
| Idiomas | Português (texto original) e inglês (versão internacional equivalente), com a mesma revisão |
| Formatos | PDF e Markdown |
| Licenças | Paper: CC BY 4.0 · Especificação: CC0 1.0 · Código: MIT · Protocolo: sem royalties |
| Integridade | As impressões digitais SHA-256 de cada arquivo são publicadas em SHA256SUMS, ao lado dos arquivos |

## Referências

**Especificações Nostr**

- [NIP-01: estrutura de eventos e assinaturas](https://github.com/nostr-protocol/nips/blob/master/01.md)
- [NIP-17: mensagens privadas](https://github.com/nostr-protocol/nips/blob/master/17.md)
- [NIP-40: expiração de eventos](https://nips.nostr.com/40)
- [NIP-44: criptografia versionada](https://github.com/nostr-protocol/nips/blob/master/44.md)
- [NIP-59: gift wrap](https://github.com/nostr-protocol/nips/blob/master/59.md)
- [NIP-15: marketplace](https://github.com/nostr-protocol/nips/blob/master/15.md)
- [NIP-99: classificados](https://github.com/nostr-protocol/nips/blob/master/99.md)

**Lightning**

- [LND AddHoldInvoice](https://lightning.engineering/api-docs/api/lnd/invoices/add-hold-invoice/index.html)
- [LND SettleInvoice](https://lightning.engineering/api-docs/api/lnd/invoices/settle-invoice/)

**Precedentes**

- [CoinDesk: cofundador do OpenBazaar explica o encerramento](https://www.coindesk.com/openbazaar-co-founder-explains-why-web-3s-answer-to-ebay-folded-its-tents)
- [Decrypt: "Decentralized Marketplace OpenBazaar To Close Unless Community Donates $100k" (26/09/2020)](https://decrypt.co/43028/decentralized-marketplace-openbazaar-to-close-unless-community-donates)
- [OpenBazaar: "OpenBazaar needs your support" (2020)](https://medium.com/@therealopenbazaar/openbazaar-needs-your-support-75fe7e117ad1)
- [Wikipedia: OpenBazaar](https://www.wikipedia.org/wiki/OpenBazaar)
- [Arps e Christin, "Open Market or Ghost Town? The Curious Case of OpenBazaar" (FC 2020)](https://www.andrew.cmu.edu/user/nicolasc/publications/Arps-FC20.pdf)
- [Shopstr na Umbrel](https://apps.umbrel.com/app/shopstr)
- [Plebeian Market no GitHub](https://www.github.com/PlebeianTech/plebeian-market)
- [Plebeian Market: trabalho conjunto no NIP-99](https://plebeianmarket.substack.com/p/plebeian-updates-282)
- [ONDC: repositório oficial e documentação do protocolo](https://github.com/ONDC-Official)
- [Srinivasan e Bhoi, "Beckn Protocol: Orchestrating Our Digital Future" (IIMB)](https://digest.iimb.ac.in/?p=22376)
- [IBM: What is ONDC?](https://www.ibm.com/think/topics/ondc)
- [PYMNTS: "Open Network for Digital Commerce: The Multiverse of Platforms" (2023)](https://www.pymnts.com/cpi-posts/open-network-for-digital-commerce-the-multiverse-of-platforms/)
- ["Beyond Platforms: Growing Distributed Transaction Networks for Digital Commerce" (arXiv 2504.18602)](https://arxiv.org/pdf/2504.18602)

**Fundamentos**

- Coase, R. H. "The Nature of the Firm". *Economica*, 1937.
- KERI (Key Event Receipt Infrastructure): pré-rotação de chaves, referência para a seção 5.4.
- Shamir, A. "How to Share a Secret". *Communications of the ACM*, 1979.
- RFC 8785: JSON Canonicalization Scheme (JCS). IETF, 2020.

**Documentos do projeto**

- DCP-RF-R00: Requisitos funcionais e regras de exceção, versão 0.1, 10/12/2026.
