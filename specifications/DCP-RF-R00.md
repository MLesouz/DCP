# DCP — Decentralized Commerce Protocol
## DCP-RF-R00 — Requisitos funcionais e regras de exceção

**Versão:** 0.1 experimental | **Data:** 10/12/2026  
**Status:** linha de base experimental candidata à revisão pública (consolidação 2); não auditada.  
**Autor:** M. Lesouz  
**Licença:** CC0 1.0 Universal (https://creativecommons.org/publicdomain/zero/1.0/)  
**Escopo:** camadas 04 (comércio) e 05 (interoperabilidade logística), com interfaces mínimas de identidade, comunicação, pagamento e reputação.

### 1. Objetivo e princípios

Nenhum prestador de serviço deve ser indispensável à rede. O protocolo não impõe comissão, moeda, operador de infraestrutura ou aplicativo exclusivo. O comerciante coordena seus próprios pedidos; entregadores e operadores controlam sua disponibilidade. Interoperabilidade não equivale a ausência de obrigações fiscais, consumeristas ou de proteção de dados. A implementação deve ser aberta e permitir migração sem autorização do aplicativo anterior.

### 2. Requisitos normativos

Neste documento, DEVE indica obrigação de conformidade; PODE indica opção. Os tempos numéricos são parâmetros experimentais, não SLAs demonstrados.

| ID | Requisito |
|---|---|
| RF-01 | O cliente DEVE manter estados comercial, logístico e financeiro separados por transação. A disputa é um estado ou fluxo complementar; não apaga fatos anteriores. |
| RF-02 | Cada evento DCP que altera estado ou serve de evidência DEVE conter um evento Nostr completo assinado, transportado como conteúdo de um rumor não assinado NIP-59 quando privado. Verificar ID, assinatura, autorização, versão e vínculos contratuais antes de aplicar. |
| RF-03 | Cada evento assinado DEVE conter `transaction_id`, `event_type`, `version`, `parents` e `sequence`, quando aplicáveis. `parents` contém IDs dos predecessores causais necessários; `sequence` é monotônico por chave operacional autorizada e transação. Duplicatas por ID são idempotentes; sequências conflitantes são registradas, não sobrescritas. |
| RF-04 | O comerciante DEVE controlar de forma durável a reserva e a geração (`assignment_epoch`) de cada atribuição. O operador DEVE manter reserva durável de capacidade compatível com a agenda, inclusive após reinício. Implementações multi-dispositivo necessitam de coordenação interna. |
| RF-05 | A contratação DEVE seguir 007A (reserva), 007B (reserva de disponibilidade), 007C (commit), com confirmação assinada de recebimento 007D. A retirada DEVE exigir geração ativa e contrato confirmado. |
| RF-06 | Dados sensíveis DEVEM circular apenas entre destinatários autorizados. Eventos contratuais DEVEM ser preservados nos registros locais, cifrados em repouso, conforme a política de retenção aplicável. Relays não são fonte exclusiva de recuperação nem garantia de exclusão. |
| RF-07 | O comprovante preferencial DEVE usar segredo aleatório de 32 bytes por pedido, gerado exclusivamente no dispositivo do consumidor por CSPRNG, vinculado apenas à transação. O pedido 003 DEVE transportar somente o compromisso. O 010 DEVE referenciar a geração vigente e o contrato confirmado, apresentar o segredo em canal privado e incluir autorização de recebimento assinada pela chave operacional do consumidor, vinculada à transação, geração e 007C. O segredo não DEVE ser revelado ao comerciante ou entregador antes da entrega; a reatribuição não exige novo segredo, salvo comprometimento. O modo PIN não substitui a autorização assinada do consumidor para um 010 plenamente verificado. O PIN alternativo DEVE ser validado privadamente por entidade autorizada, com limite de tentativas, expiração e uso único. Não publicar hash de PIN curto nem compartilhar com o entregador a chave ou segredo que permita calculá-lo antes da entrega. |
| RF-08 | A entrega e a retirada DEVEM produzir registros assinados vinculados ao contrato e à geração ativa. Uma prova de conhecimento do segredo não prova qualidade, conteúdo ou entrega física por si só; divergências são tratadas como incidentes. |
| RF-09 | Pagamentos DEVEM admitir adaptadores independentes. Recibo DCP distingue declaração de pagamento e confirmação por fonte autorizada. Não executar cobrança repetida após timeout sem consultar o estado financeiro. O protótipo usa somente valores simulados. |
| RF-10 | Carga DEVE admitir quantidade de volumes, peso bruto, dimensões externas, fragilidade, restrições de manuseio, classificação de risco, janela de entrega e necessidade de ajudante. O operador deve verificar compatibilidade. |
| RF-11 | Reputação DEVE usar evidências vinculadas a transações sem publicar dados pessoais ou pedidos completos. Provas não demonstram por si só ausência de conluio. Recuperação e rotação de chaves são requisitos antes do piloto comercial real. |
| RF-12 | Referências fiscais PODEM ser associadas a uma transação por campos privados opcionais (tipo de documento, chave de acesso ou identificador, quando aplicável). Não substituir emissão, guarda ou obrigações fiscais legais. |
| RF-13 | O protocolo DEVE suportar consulta, reenvio, reconciliação, cancelamento e contestação. Ausência de mensagem não equivale a inexistência do evento nem prova culpa. |

### 3. Envelope e evidência

Evento Nostr completo: `id`, `pubkey`, `created_at`, `kind`, `tags`, `content`, `sig`. O `content` carrega o objeto DCP. A assinatura e o ID NIP-01 cobrem o conteúdo e os campos assinados; não duplicar `issuer` e `created_at` no payload, salvo semântica distinta expressamente definida. A chave operacional precisa estar autorizada para o papel na transação. O `created_at` não é carimbo de tempo independente.

Para comunicação privada: objeto assinado → conteúdo de rumor não assinado → seal kind 13 → gift wrap kind 1059, individual por destinatário. O kind 21059 pode ser usado somente para mensagens descartáveis; compromissos e comprovantes exigem persistência local e transporte recuperável. O kind interno DCP e a codificação exata ficam para DCP-API-R00; não se reivindica um kind oficial. O cliente verifica o conteúdo assinado, a vinculação à contraparte e a autorização, mesmo se a mensagem vier de relay ou retransmissor alternativo. A exportação de evidências deve ser seletiva e restrita às partes autorizadas.

### 4. DAG e processamento

- Os pais são IDs Nostr dos eventos assinados internos, não IDs dos gift wraps. Não é necessário referenciar todos os eventos conhecidos, apenas predecessores causais necessários e, quando houver, o evento anterior do emissor na mesma transação.
- Eventos sem pais disponíveis ficam pendentes, em buffer limitado; solicitar dependências pelos canais privados e reconciliar. Não consultar publicamente por identificadores comerciais sensíveis.
- Assinaturas inválidas, papéis não autorizados, referências cruzadas entre transações, ciclos detectados e transições inválidas são rejeitados. Eventos conflitantes assinados são preservados como evidência, sem escolher automaticamente pelo relógio.
- A sequência é por chave operacional dentro da transação; rotação exige vínculo de autorização explícito. Cada identidade comercial DEVE possuir uma chave mestra, preferencialmente offline, e chaves operacionais distintas. A mestra assina certificados e revogações. A sequência pertence à chave operacional, não à mestra. A recuperação da mestra por mecanismo de recuperação previamente configurado permanece requisito pré-piloto.

**Certificado operacional (interface normativa):** objeto assinado pela mestra com `identity_pubkey`, `operational_pubkey`, `role`, `scope` (eventos autorizados e, se aplicável, transações), `not_before`, `not_after`, `serial`, `version`; seu ID assinado é referenciado por `authorization_id` nos eventos. A API DEVE definir codificação canônica, kinds experimentais, vínculo com identidade contratual, política de frescor, distribuição e verificação de revogações assinadas. O certificado não autoriza a chave a escrever fora do escopo. Revogação pública identifica certificado/chave e vigência, sem dados pessoais de pedidos. Evidência histórica não é invalidada automaticamente pela revogação; ausência de consulta recente ou conflito de datas exige reconciliação. No protótipo, uma chave por participante é uma simplificação explícita, não conformidade integral.
- Não usar ordenação total por `created_at`. O prazo limita a execução de uma ação, não invalida retroativamente uma evidência recebida tarde. A tolerância de relógio para certificados deve ser definida no API/QA; prazos curtos de contratação são medidos localmente, sem comparação de relógios entre dispositivos.

### 5. Estados e contratação logística

Comercial: SOLICITADO → CONFIRMADO → EM_PREPARO → PRONTO → CONCLUÍDO (ou REJEITADO, EXPIRADO ou CANCELADO, conforme estado e contrato).
Logístico: NÃO_ATRIBUÍDO → CONSULTA → RESERVA → PREPARADO_PARA_COMMIT → COMMIT_PENDENTE_ACK → CONTRATADO → RETIRADO → ENTREGUE. Estados adicionais: INCERTO, CANCELADO, INCIDENTE.
Financeiro: PENDENTE → CONFIRMADO → LIQUIDADO; estados adicionais: FALHA, REEMBOLSO_PENDENTE, REEMBOLSADO. Adaptadores podem não ter todos os estados.

| Evento | Emissor | Regra |
|---|---|---|
| 007A | Comerciante | Reserva com `assignment_epoch`, lance referenciado e prazo de resposta. |
| 007B | Operador/entregador | Persiste a reserva de capacidade; referencia 007A e informa a janela de commit em segundos, medida no relógio local do operador a partir do envio de 007B. |
| 007C | Comerciante | Persiste intenção de commit, referencia 007B, envia contrato e dados privados necessários ao selecionado. |
| 007D | Operador/entregador | Após receber 007C válido dentro do prazo, persiste compromisso e emite ACK assinado referenciando 007C. Reenvia ACK de forma idempotente. |

Se 007C não for recebido até o prazo local de 007B, a reserva expira para o operador. Uma 007C tardia não cria novo compromisso. Se 007D não chegar, o comerciante entra em INCERTO, consulta e reenvia. Não presume aceite pela publicação em relay. Após janela de reconciliação, pode invalidar a geração antiga e recontratar somente se não houve retirada e o ponto de retirada consegue impedir a liberação por geração antiga. A retirada exige confirmação 007D, geração vigente e validação no ponto de custódia. Se a retirada não puder ser descartada, encaminhar para incidente antes de recontratar. A 007D assinada PODE ser apresentada diretamente por QR no balcão, com verificação de assinatura, autorização operacional, referência à 007C e geração vigente no registro durável do comerciante. Não aceitar se o estado local ou a autorização não puderem ser verificados. Se o comerciante invalidar uma geração cujo entregador recebeu 007C válida no prazo e iniciou deslocamento de boa-fé, o comerciante DEVE reconhecer a compensação de deslocamento pactuada previamente, salvo inadimplemento comprovado do entregador ou disposição legal aplicável. Definir valor, teto e evidência de deslocamento na proposta/contrato; a cobrança efetiva não é automática sem evidência suficiente. Sem consenso global, partição de rede pode produzir visões divergentes; não há promessa de atomicidade ou ausência absoluta de compromissos conflitantes.

### 6. Eventos funcionais

001 perfil; 002 catálogo; 003 pedido; 004 confirmação comercial; 005 consulta de frete; 006 proposta; 007A/B/C/D contratação; 008 confirmação financeira; 009 retirada; 010 entrega; 011 avaliação; 012 disputa; 013 resolução; 014 cancelamento. Os códigos são internos, não kinds oficiais. Consulta de estado, ACK de transporte e solicitação de reenvio serão mensagens auxiliares da API.

### 7. Exceções

| Falha | Tratamento |
|---|---|
| 007A sem 007B | Expirar reserva, selecionar proposta ainda válida. |
| 007B sem 007C | Expirar no operador após prazo; rejeitar commit tardio. |
| 007C sem 007D | Estado INCERTO, reconciliação, eventual cancelamento por geração com salvaguarda de custódia e compensação. |
| Duplo compromisso | Guardar evidências assinadas e investigar incompatibilidade real de agenda; não aplicar banimento global automático. |
| Cancelamento pré-retirada | Invalidar autorização e aplicar compensação contratual/legal quando cabível. |
| Falha pós-retirada | Abrir incidente, reconciliar custódia e só então resgatar ou reenviar. Priorizar segurança física. |
| Cliente ausente ou PIN negado | Registrar tentativa privada; seguir devolução ou disputa conforme contrato e legislação. |
| Queda de rede/relay | Persistir eventos e retransmitir por canais alternativos; nenhuma nova retirada sem validação da geração ativa. |
| Duplicata/fora de ordem | Idempotência, buffer limitado e solicitação de predecessores. |
| Pagamento incerto | Consultar adaptador antes de repetir; tratar reembolso e pagamento separadamente. |
| Chave comprometida | Suspender novas autorizações para chave revogada; preservar provas históricas e iniciar recuperação. |

### 8. Comprovante e Lightning

No protótipo, o consumidor gera segredo aleatório de 256 bits independente do pagamento. Compromisso experimental: SHA-256 dos bytes ASCII `DCP-DELIVERY-v1` seguidos por byte zero, transaction_id de 32 bytes (hex decodificado) e segredo de 32 bytes. Somente o compromisso integra o 003. QR privado transmite o segredo e autorização assinada pelo consumidor para a transação, geração vigente e 007C, no ato da entrega. Uma autorização de recebimento não substitui prova de qualidade física. Se o segredo vazar, abrir incidente e não reutilizar a prova. A confirmação não pode ser criada apenas por comerciante e entregador antes de participação do consumidor. O modo PIN exige verificador privado com segredo separado e tentativas limitadas, inclusive em diferentes dispositivos; sem verificador acessível, usar QR ou registrar pendência, nunca aceitar por falha.

HODL invoices são extensão posterior: o hash exigido pela Lightning é SHA-256 da pré-imagem de 32 bytes. Usar pré-imagem financeira aleatória independente do segredo comercial; uma derivação pública do segredo comercial é computável por qualquer pessoa que o conheça. Não divulgar pré-imagem em histórico público nem em evidências para árbitros antes da liquidação. A liberação de uma fatura não torna entrega física ou múltiplos pagamentos atômicos. Definir cancelamento, HTLC/CLTV, liquidez, arbitragem e exposição antes de fundos reais.

### 9. Parâmetros experimentais (não normativos)

Oferta: 30 s; resposta à reserva: 15 s; janela de commit após 007B: 15 s; reconciliação inicial: 30 s; espera no destino: 10 min (apenas piloto, configurável e sujeito ao contrato). Medir latência, perdas, retransmissões e comportamento com relógios divergentes; revisar parâmetros após ensaio. Os prazos não são evidência independente do instante de recebimento.

### 10. Governança e plano de implantação

Os fundadores atuam provisoriamente como editores da especificação experimental, com decisões, versões, discussões e alterações públicas. A submissão de uma NIP não garante aceitação nem transfere automaticamente governança. Até existir processo público definido, manter histórico aberto, possibilidade de implementações alternativas e fork. Nome DCP provisório.

1. RF e API mínimos, com regras de autorização e vetores de teste.
2. Em paralelo, protótipo descartável de contratação e comprovante com dados sintéticos, sem pagamentos reais, usando três relays independentes compatíveis; ambiente local quando necessário. Segurança básica e testes de falha desde o primeiro código.
3. SEC e QA ampliados com medições reais, modelo de ameaças, rotação e recuperação de chaves.
4. Segundo cliente produzido por desenvolvedor independente usando especificação pública e vetores de teste, sem depender do código do primeiro para esclarecer regras.
5. WP, ECO e plano de MVP comercial, incluindo descoberta, aquisição de demanda, sustentabilidade dos operadores, conformidade e privacidade.
6. Piloto local para comércio e logística agendada; piloto de restaurantes separado para despacho em tempo real.

### 11. Critérios mínimos de aceitação

- Duas propostas simultâneas e dois comerciantes disputando a mesma disponibilidade: sem duplicidade incompatível em clientes conformes sob as condições testadas.
- Perder cada mensagem do handshake separadamente; duplicar, atrasar, inverter ordem; desligar e reiniciar cada parte; recuperar estado sem dupla liberação física.
- Testar commit tardio, ACK perdido, rotação de chave, tentativa de retirada por geração inválida, evento forjado e DAG incompleto.
- Árbitro verifica evidência exportada sem chave privada de comunicação. Nenhum endereço, telefone, segredo de entrega ou conteúdo privado nos relays públicos.
- Comerciante e entregador sem autorização assinada do consumidor não conseguem produzir 010 plenamente válido; testar segredo falso, assinatura adulterada, replay e geração incorreta.
- Aceitar 007D presencial válida da geração vigente mesmo com relay indisponível; rejeitar geração invalidada. Testar compensação por deslocamento e revogação de chave operacional.
- PIN não é verificável offline por terceiros; limitar tentativas, expirar e impedir reuso. Testar QR inválido e recusa do cliente.
- Medir P50/P95/P99 para entrega de mensagens e contratação, taxas de timeout, retransmissão, ambiguidades e compensações; metas anteriores de 3/15/30 s são hipóteses.
- Desligar infraestrutura do fundador; testar migração de catálogo, identidade recuperável, histórico autorizado e reputação entre clientes sem depender do operador anterior.

### 12. Pendências e referências

Ainda não resolvidos: kind e JSON Schema definitivos; semântica exata de relógios e prazo; codificação e verificação interoperável de certificados operacionais e recuperação da chave mestra; verificador privado de PIN; política de dados e retenção; pagamentos condicionados e arbitragem; modelo econômico de descoberta e demanda. Não utilizar em produção antes de validação de segurança e conformidade.

Referências técnicas consultadas:
- NIP-01: https://github.com/nostr-protocol/nips/blob/master/01.md
- NIP-17: https://github.com/nostr-protocol/nips/blob/master/17.md
- NIP-59: https://github.com/nostr-protocol/nips/blob/master/59.md
- NIP-40: https://nips.nostr.com/40
- LND AddHoldInvoice: https://lightning.engineering/api-docs/api/lnd/invoices/add-hold-invoice/index.html
- LND SettleInvoice: https://lightning.engineering/api-docs/api/lnd/invoices/settle-invoice/
