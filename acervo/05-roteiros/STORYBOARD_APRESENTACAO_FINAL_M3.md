<!-- Cópia do storyboard da missão M3-FINAL-01 (29/11/2026), usado na produção M3-FINAL-02. Ajustes de produção (ver TEXTOS_E_NOTAS da versão consolidada): slide 09 usa AT-G como panorama e recorte do UC-02; sem frames extras de revelação; slides 19–21 usam os dados corrigidos de METRICAS_CONSOLIDADAS_SEMESTRE.md §9. -->

# Storyboard — Apresentação Final da Milestone 3 (proposta para revisão)

> **Status:** PROPOSTA · NÃO HOMOLOGADA. Missão M3-FINAL-01 (29/11/2026). Substitui todas as propostas anteriores de revisão da apresentação da M3. Nenhum slide foi construído e o Figma não foi editado.
> **Apresentador único:** Henrique Bonatto. A fala representa o trabalho **da equipe** ("nós especificamos", "a equipe modelou"); Henrique não é apresentado como autor exclusivo.
> **Princípio:** *o slide mostra; Henrique explica; a narrativa conecta.*
> **Duração proposta:** **14:10** em 23 slides principais, com margem de 0:50 até o limite de 15:00 (R67 §8.3; R69 §4). Os slides de reserva ficam fora da contagem.

## 0. Regras de produção (para a próxima missão)

### 0.1 Identidade visual — reutilizar exatamente a da M2/M3

Os valores abaixo vêm dos frames reais (M2N `6330:3326` e M3 `Zd6KzeEU816Hubpjvr9nX3`, página `0:1`):

- **Formato:** frames de 1920×1080 (16:9), fundo `#fdfbff`, fonte **Geist** (SemiBold, Medium e Regular).
- **Cores:** azul principal `#00567c`; títulos `#12222b`; texto secundário `#4a5966`; verde de apoio `#2b7566`; destaques `#edf5fa` (azul) e `#ecf6f0` (verde); divisores `#d9e3eb`.
- **Cartões de tabela:** borda `#bfd4e0`, cabeçalho `#eef7fa`, nome em `#00547d`. Na variante verde: `#adccbd`, `#def1e0` e `#337054`.
- **Grade fixa:**
  - categoria em (84, 49), SemiBold 20, azul, caixa alta;
  - título em (83, 103), SemiBold 53;
  - legenda em (84, 185), Regular 25 → **26** (ajuste mínimo para a referência de 26–32 px);
  - linha de rodapé em y 1008;
  - rodapé "FÁBRICA DE SOFTWARE / REDE DE APOIO";
  - contador "NN / 23" alinhado à direita;
  - camada oculta "NOTAS DO APRESENTADOR · OCULTAS".
- **Legibilidade:**
  - títulos com 53 px (manter; faixa de 52–76);
  - palavras-chave e frases curtas com 28–40 px;
  - rótulos de diagrama com no mínimo 24 px;
  - se não couber, dividir o conteúdo em etapas, nunca reduzir a fonte.
- **Base de produção:** duplicar os frames da M3 v1 e da M2N como base. Nenhum modelo genérico, cor ou componente novo.

### 0.2 Dinâmica disponível no Figma (sem recurso não validado)

Usar só técnicas já viáveis no modo de apresentação do Figma:

- sequência de frames quase idênticos, cada um acrescentando ou destacando um elemento ("revelação por frame", contada como um único slide no roteiro);
- realce por opacidade (elementos não focados a 35%);
- moldura de destaque azul `#00567c` com 4 px;
- transição *Smart Animate* entre frames-irmãos, só se for testada no ensaio; sem ela, o corte seco funciona igual.

Não usar animação decorativa.

### 0.3 Convenções técnicas (preservadas das auditorias)

- Nomes físicos reais do SQL V1, FKs compostas com `rede_id`, `*` para coluna anulável, cardinalidade no formato "referenciado : referenciante".
- Distinguir integridade estrutural (o SQL garante) de comportamento (a aplicação, que **não está implementada**, garantiria).
- Recortes didáticos não são modelos canônicos. Nada está homologado.

## 1. Narrativa em uma frase por capítulo

| Capítulo | Pergunta | Mensagem |
|---|---|---|
| Abertura | Por que o produto existe? | Quando o cuidado é dividido entre várias pessoas, a informação se perde na troca de plantão, e o Rede de Apoio existe para que isso não aconteça |
| Produto | Como resolvemos? | Uma rede única, com papéis claros, que organiza plantões, registros e saúde |
| Experiência | Como funciona? | Bruno pede a troca, alguém assume, e o histórico continua íntegro (demonstração no protótipo) |
| Engenharia | Como especificamos? | A jornada virou casos de uso, classes e mensagens, com rastreabilidade até a tabela |
| Banco de dados | Como estruturamos a informação? | 34 tabelas que guardam quem, quando e o quê, com regras que o próprio banco impõe |
| Processo | Como construímos? | Três milestones, 190 issues, métricas medidas com honestidade |
| Encerramento | O que entregamos? | Uma especificação completa e rastreável, pronta para ser implementada |

## 2. Storyboard

Cada slide traz os 14 campos pedidos: nº · capítulo · título · objetivo · mensagem · artefato · texto visível · composição · dinâmica · fala · transição · tempo · fonte · exigência acadêmica.

---

### 01 · ABERTURA · Rede de Apoio a Cuidadores de Idosos — 0:15
- **Objetivo:** abrir com o produto, não com a disciplina.
- **Mensagem:** "Cuidado compartilhado, informação organizada."
- **Artefato:** capa da M3 v1 (`2:2`, PNG `acervo/.../M3-01_…_2-2.png`), com o slogan da tela T01 do protótipo (Figma `6223:6272`: "Cuidado compartilhado, informação organizada").
- **Texto visível:** MILESTONE 3 · APRESENTAÇÃO FINAL | Rede de Apoio a Cuidadores de Idosos | Cuidado compartilhado, informação organizada.
- **Composição:** grade da capa da M3; à direita, o mockup da T01 em 390×844, reduzido a cerca de 60%.
- **Dinâmica:** nenhuma.
- **Fala:** abertura curta e apresentação do tema; "hoje mostramos o projeto inteiro do semestre".
- **Transição:** "Para entender por que este produto existe, vamos conhecer a Dona Helena."
- **Fonte:** M3 v1; protótipo T01. **Exigência:** descrição do produto (R67 §8).

### 02 · ABERTURA · O problema — 0:40
- **Objetivo:** criar empatia com uma situação concreta.
- **Mensagem:** a informação se perde entre um plantão e outro.
- **Artefato:** slide 03 da M3 v1 (`2:36`), com as perguntas QUEM / QUANDO / O QUE, e a frase da RFP (R69 §1), parafraseada.
- **Texto visível:** "14h · Bruno tem plantão. Surge um imprevisto." | QUEM assume? · QUANDO foi combinado? · O QUE já foi feito? | "Dose duplicada. Esquecimento. Ansiedade."
- **Composição:** linha do tempo horizontal 10h → 14h → 18h com o bloco do plantão de Bruno; três cartões QUEM/QUANDO/O QUE em `#edf5fa`.
- **Dinâmica:** revelação por frame. (1) Linha do tempo com o plantão; (2) o imprevisto aparece; (3) os três cartões.
- **Fala:**
  - Dona Helena é cuidada por uma rede familiar fictícia: Ana é a Familiar Principal; Bruno e Carla dão apoio.
  - Hoje a troca de plantão é combinada por mensagem e se perde.
  - Riscos citados na RFP: medicação repetida ou esquecida, sintomas que não chegam ao próximo cuidador.
- **Transição:** "Foi a partir desse problema que montamos o nosso PM Canvas."
- **Fonte:** RFP R69 §1; M2N 03; M3 v1 03. **Exigência:** descrição do produto.

### 03 · ABERTURA · Proposta de valor — 0:40
- **Objetivo:** pitch, isto é, o valor da solução e o objetivo.
- **Mensagem:** uma rede única para organizar e registrar o cuidado, com acesso conforme o papel de cada um.
- **Artefato:** PM Canvas da M1 (Figma `6007:1227` e `5496:464`) e os quatro pilares do slide S04 da M1 (`6007:1251`).
- **Texto visível:** Rotina · Registros · Rede · Rastreabilidade | OBJETIVO SMART · até 08/12/2026: especificar a solução e orientar a implementação.
- **Composição:** quatro cartões-pilar (ícone mais duas palavras) e uma faixa inferior verde `#ecf6f0` com o objetivo SMART.
- **Dinâmica:** os pilares acendem um a um, cada um ligado a uma das perguntas do slide 02 (QUEM → Rede; QUANDO → Rotina; O QUE → Registros e Rastreabilidade).
- **Fala:**
  - Benefícios do PM Canvas: continuidade entre plantões, menos falha de comunicação, responsáveis claros, histórico acessível.
  - O objetivo SMART era **especificar** a solução neste semestre, não implementá-la.
- **Transição:** "Quem construiu isso?"
- **Fonte:** PM Canvas (M1). **Exigência:** descrição do produto; a M1 pedia o PM Canvas.

### 04 · EQUIPE · Quem constrói o Rede de Apoio — 0:30
- **Objetivo:** identificar a equipe como autora coletiva.
- **Mensagem:** quatro frentes, um produto.
- **Artefato:** slide 02 da M3 v1 (`2:12`), com as fotos já existentes no Figma.
- **Texto visível:** nomes e frentes, como no original.
- **Composição:** igual ao original.
- **Dinâmica:** nenhuma.
- **Fala:**
  - Henrique se apresenta como porta-voz da equipe e nomeia os quatro integrantes e as frentes de cada um.
  - "Todos participaram de requisitos, protótipo, UML e banco." Esta frase deve ser **confirmada pela equipe** antes de ser usada.
- **Transição:** "Para quem é o produto?"
- **Fonte:** M1 S07; M2; M3 v1. **Exigência:** equipe (R67 §8).
- **Pendência:** confirmar se os nomes ficam abreviados, como na M2, ou completos, como na Monitoria 1. Fotos não vão para o repositório público.

### 05 · PRODUTO · Quem usa e o que cada um pode fazer — 0:25
- **Objetivo:** apresentar atores e responsabilidades.
- **Mensagem:** conta, participação e permissão não são a mesma coisa.
- **Artefato:** slide 04 da M2N (`6330:3346`, PNG `M2N-04_…`), reaproveitado com a grade da M3.
- **Texto visível:** Familiar Principal · Apoio / Emergência · Profissional da Saúde · Pessoa Idosa (somente leitura) | "Plantonista atual é condição, não papel."
- **Composição:** quatro cartões numerados e uma faixa inferior.
- **Dinâmica:** nenhuma (o slide é rápido).
- **Fala:**
  - Ana é a Principal: existe exatamente uma Principal ativa por rede.
  - Os papéis familiares se acumulam.
  - O Profissional da Saúde é uma categoria separada.
  - Dona Helena consulta o próprio cuidado sem alterar nada (RF30/US-036).
- **Transição:** "Como essas pessoas navegam no produto?"
- **Fonte:** `docs/02_BUSINESS_RULES/USERS_AND_ROLES.md`; CLAUDE.md. **Exigência:** descrição do produto.

### 06 · EXPERIÊNCIA · Site Map — 0:25
- **Objetivo:** dar o mapa antes da demonstração.
- **Mensagem:** 17 telas em cinco áreas; a jornada de hoje passa por quatro delas.
- **Artefato:** Site Map oficial (`entrega/m3-final-2026/img/sitemap/SiteMap_5003-42.png`, Figma `5003:42`); variante legível no slide 06 da M2N (`6330:3366`).
- **Texto visível:** T01–T17 | o caminho destacado T03 Home → T04 Calendário → T08 Medicamentos → T07 Histórico.
- **Composição:** M2N 06 com o resto do mapa a 35% de opacidade e o caminho da demonstração em azul.
- **Dinâmica:** o caminho é destacado em um segundo frame.
- **Fala:** o mapa foi aprovado na M1 e preservado; as áreas são Agenda, Registros, Saúde, Rede e Controle.
- **Transição:** "Vamos ver isso funcionando."
- **Fonte:** SiteMap; M1 S06. **Exigência:** o Site Map foi entregue na M1 e na M2 e serve de contexto aqui.

### 07 · EXPERIÊNCIA · Demonstração guiada — 1:15
- **Objetivo:** mostrar a jornada da troca de plantão e do registro com histórico.
- **Mensagem:** pedir, responder, assumir e registrar sem apagar.
- **Artefato:** protótipo no Figma canônico, página `Fluxo Final — CORREÇÕES AUDITORIA` (`6223:6270`), seção `M2 · FECHAMENTO AUD-M2-013 — E06 E07 E16` (`6495:9547`). É a versão usada na M2 e verificada estruturalmente em 09/11 (10/10 rotas `ON_CLICK`; PR #137).
- **Texto visível:** slide-ponte com "DEMONSTRAÇÃO · protótipo navegável · dados de exemplo" e o botão ABRIR PROTÓTIPO ↗ (modelo do M2N 08).
- **Roteiro de cliques:** T04 semana (`6223:6364`) → E06 Solicitar troca (`6495:9548`) → E06-P Pendente (`6497:9613`) → E07-R Recebidas (`6497:9647`) → E07 Responder (`6495:9582`) → E07-A Aceita + N01 (`6497:9681`) → T04 após o aceite (`6499:9691`) → T08 (`6223:6593`) → E16 Registrar administração (`6495:9616`) → E16-S (`6497:9783`) → E16-V Histórico versionado (`6497:9885`). Opcional, se houver tempo: E07-409 (`6497:9749`) e E16-N (`6497:9919`).
- **Dinâmica:** navegação ao vivo no modo de apresentação. Henrique **não** clica fora do roteiro.
- **Fala:**
  - "Nos dados de exemplo do protótipo, quem pede a troca é a Juliana e quem assume é o Bruno; é a mesma situação da Dona Helena com outros nomes."
  - A resposta só muda o responsável no aceite; existe o conflito 409 se o plantão mudou.
  - A administração registra autoria e horário; a correção cria a versão 2 sem apagar a 1.
  - É protótipo: não há back-end, transação ou notificação real.
- **Transição:** "Por trás de cada clique há uma especificação."
- **Fonte:** `TESTES-NAVEGACAO-M2-2026-11-09.md` (PR #137). **Exigência:** demonstração do produto (descrição do produto); protótipo da M2.
- **Alternativa se a demonstração falhar:** ver a seção 4.

### 08 · ENGENHARIA · Do clique à especificação — 0:30
- **Objetivo:** mostrar que tudo tem origem em requisito.
- **Mensagem:** um requisito atravessa todos os artefatos.
- **Artefato:** slide 12 da M3 v1 (`6:31`): cadeia RF09 → US-012/US-013 → U-16/U-17 → SolicitacaoTrocaPlantao → solicitacao_troca_plantao, com a natureza de cada vínculo.
- **Texto visível:** os cinco elos e as etiquetas CANÔNICO / DOCUMENTADO / DOCUMENTADO POR GRUPO / ANALÍTICO.
- **Composição:** original da M3 v1, com rótulos de no mínimo 24 px.
- **Dinâmica:** os elos aparecem da esquerda para a direita (3 frames).
- **Fala:**
  - 30 RF e 36 US, cada US com exatamente um requisito de origem e critérios de aceite.
  - O próximo bloco mostra cada tipo de diagrama.
  - "Nenhuma cadeia está homologada; a ligação direta RF → tabela vem de uma análise ainda não mesclada."
- **Transição:** "Primeiro, a jornada inteira."
- **Fonte:** `MATRIZ_RASTREABILIDADE_TECNICA.md`; PR #126. **Exigência:** Documentação do Projeto (40); UML.

### 09 · ENGENHARIA · Jornada e casos de uso — 0:30
- **Objetivo:** explicar para que servem os diagramas de atividades e de casos de uso.
- **Mensagem:** a atividade mostra o fluxo; o caso de uso mostra quem faz o quê.
- **Artefato:** AT-G (`6431:3326`, `entrega/m3-final-2026/img/uml/AT-G_6431-3326.png`) e UC-G (`6432:3326`). Os dois são CANDIDATO · NÃO HOMOLOGADO.
- **Texto visível:** ATIVIDADES · "o fluxo do cuidado" | CASOS DE USO · "atores e objetivos".
- **Composição:** os dois diagramas lado a lado em miniatura; uma lupa (recorte ampliado do próprio PNG) sobre "solicitar e responder troca" em cada um.
- **Dinâmica:** frame 1 com as miniaturas; frame 2 com os recortes ampliados.
- **Fala:** as pranchas gerais foram consolidadas depois da M2 e integram os quatro domínios; os 19 diagramas por domínio estão no documento.
- **Transição:** "E quais objetos participam?"
- **Fonte:** `docs/uml/modelagem-geral/AT-G.md`, `UC-G.md`. **Exigência:** Diagramas UML (20).

### 10 · ENGENHARIA · Classes — 0:30
- **Objetivo:** mostrar o modelo conceitual.
- **Mensagem:** classe não é tabela; o modelo de domínio fala de responsabilidades.
- **Artefato:** CL-G (`6434:3326`) com um recorte de CL-02 (`6263:3484`, PNG em `img/uml/m2/`) mostrando Plantao, SolicitacaoTrocaPlantao, MembroRede e os três papéis.
- **Texto visível:** MembroRede 1 — 0..* Trocas (solicitante · destinatário) | 0..1 (respondente).
- **Composição:** CL-G esmaecido ao fundo e o recorte de CL-02 em destaque.
- **Dinâmica:** zoom em 2 frames.
- **Fala:** a mesma classe se associa três vezes à troca; essa multiplicidade volta no banco.
- **Transição:** "E como os objetos conversam na troca?"
- **Fonte:** CL-02; `especificacao-para-figma/dominio-B-organizacao/CL-02.md`. **Exigência:** UML.

### 11 · ENGENHARIA · Sequência da resposta — 0:30
- **Objetivo:** explicar a regra de comportamento.
- **Mensagem:** aceitar, recusar ou dar conflito 409; o aviso N01 só no aceite.
- **Artefato:** recorte do SQ-02 (`6265:3484`) e/ou M2N 12 (`6353:3456`).
- **Texto visível:** alt [aceitar] · alt [recusar] · alt [versão obsoleta → 409] | "N01 só no aceite".
- **Composição:** três faixas `alt` com destaque alternado.
- **Dinâmica:** uma faixa por frame (3 frames).
- **Fala:** o serviço revalida a versão do plantão; essa é uma regra da aplicação, não do banco, e isso vai importar no próximo bloco.
- **Transição:** "Agora, onde tudo isso fica guardado."
- **Fonte:** SQ-02; `SQ-02.md`. **Exigência:** UML.

### 12 · BANCO · O modelo completo — 0:45
- **Objetivo:** dar escala e situar o banco **como evolução da M2**.
- **Mensagem:** um único esquema com 34 tabelas, que já mostramos na M2 e que agora explicamos relação por relação.
- **Artefato:** slide 05 da M3 v1 (`4:2`), com o EER geral nativo (`entrega/sql-eer/diagrama_geral.png`).
- **Texto visível:** 34 tabelas · 305 colunas · 79 FK · 50 CHECK · 44 UNIQUE | "Já apresentado na M2: agora, as regras."
- **Composição:** o EER geral à esquerda; seis indicadores à direita; faixa A · B · C1 · C2 · D embaixo.
- **Dinâmica:** frame 2 colore as regiões do EER geral pelos cinco recortes.
- **Fala:**
  - O modelo é o MySQL 8.4 com o `.mwb` do Workbench.
  - Há seis diagramas nativos (na reserva).
  - Os números vêm do SQL consolidado e do dicionário físico.
- **Transição:** "Começando por quem faz parte da rede."
- **Fonte:** `01_schema_completo_v1.sql`; `DICIONARIO_DE_DADOS_V1.md`. **Exigência:** Modelagem do BD (destaque da M3; R67 §8.3).

### 13 · BANCO · A · Identidade e rede — 0:55
- **Objetivo:** relações, cardinalidades e regras do domínio A.
- **Mensagem:** no máximo uma rede por pessoa idosa e no máximo uma Principal por rede, garantidos pelo banco.
- **Artefato:** recorte M3-DB-A (`4:35`).
- **Texto visível:** como no original (nomes físicos; `uq_rede_idoso_v1`; FK `(rede_id, membro_id, categoria_exigida)`; `uq_papel_principal_rede`; 1 : 0..1 · 1 : 0..*), com no mínimo 24 px.
- **Composição:** original da M3 v1.
- **Dinâmica:** revelação em 3 frames: (1) `pessoa_idosa` → `rede_cuidado`, 1 : 0..1; (2) `membro_rede`, 1 : 0..*; (3) `atribuicao_papel_familiar` e o quadro SQL × aplicação.
- **Fala:**
  - A FK composta com a categoria impede que um Profissional receba papel familiar.
  - A UNIQUE sobre a coluna gerada `principal_ativo_rede` impede uma segunda Principal ativa.
  - O "pelo menos uma Principal e um Profissional" é responsabilidade da transação da aplicação (DB-002, DB-004).
- **Transição:** "Com a rede formada, vem a escala de Bruno."
- **Fonte:** SQL V1; dicionário. **Exigência:** Modelagem do BD.

### 14 · BANCO · B · Plantões e trocas — 0:55
- **Objetivo:** mostrar o isolamento por rede com FKs compostas.
- **Mensagem:** uma troca não consegue apontar para um plantão ou um membro de outra rede.
- **Artefato:** recorte M3-DB-B (`4:83`).
- **Texto visível:** como no original (FK `(rede_id, membro_responsavel_id)`, quatro FKs da troca, `respondido_por_membro_id*`).
- **Composição:** original.
- **Dinâmica:** (1) `membro_rede` → `plantao`; (2) a solicitação e os três papéis; (3) os quadros "Escopo da rede (SQL)" e "Regras do serviço".
- **Fala:**
  - É o espelho do CL-02 do slide 10: três papéis, o respondente opcional.
  - Quem pode aceitar, o 409 e o N01 continuam com o serviço (ligação com o slide 11).
- **Transição:** "Enquanto isso, a rotina de Dona Helena continua."
- **Fonte:** SQL V1. **Exigência:** Modelagem do BD.

### 15 · BANCO · C1 · Medicação e programação — 0:50
- **Objetivo:** separar o previsto do realizado.
- **Mensagem:** a ocorrência é o previsto, a administração é o fato; a falta de registro não prova omissão.
- **Artefato:** recorte M3-DB-C1 (`5:2`).
- **Texto visível:** como no original (`uq_regime_versao`, `ck_ocorrencia_origem`, `uq_administracao_ocorrencia_v1`, "Avulsa: ocorrencia_id nulo").
- **Composição:** original.
- **Dinâmica:** (1) a cadeia medicamento → regime → horário; (2) a ocorrência com o CHECK XOR; (3) a administração com a UNIQUE e o quadro "Leitura correta".
- **Fala:** liga com a demonstração (E16, administração às 12h05 da ocorrência das 12h00) e cita DB-011, DB-021 e DB-029.
- **Transição:** "E o que acontece quando alguém erra um registro?"
- **Fonte:** SQL V1. **Exigência:** Modelagem do BD.

### 16 · BANCO · C2 · Diário, correções e anexos — 0:45
- **Objetivo:** imutabilidade por modelagem.
- **Mensagem:** corrigir cria uma versão nova; o original permanece.
- **Artefato:** recorte M3-DB-C2 (`5:66`).
- **Texto visível:** como no original (`uq_correcao_registro_versao`, `ck_anexo_pai`).
- **Composição:** original.
- **Dinâmica:** (1) registro → correção; (2) os três pais do anexo e o CHECK.
- **Fala:**
  - Liga com E16-V (v1 preservada, v2 vinculada).
  - O SQL não bloqueia UPDATE ou DELETE; isso caberia à aplicação e à operação (DB-008, DB-034, DB-035).
- **Transição:** "E quem fez cada coisa?"
- **Fonte:** SQL V1. **Exigência:** Modelagem do BD.

### 17 · BANCO · D · Governança — 0:35
- **Objetivo:** mostrar os serviços transversais.
- **Mensagem:** auditoria, entrega técnica de avisos e idempotência atendem todos os domínios.
- **Artefato:** recorte M3-DB-D (`5:117`).
- **Texto visível:** como no original ("Sem FK entre as três tabelas · entrega técnica ≠ Central de Notificações").
- **Composição:** original.
- **Dinâmica:** as três colunas aparecem uma a uma.
- **Fala:**
  - Acesso negado também é auditado.
  - A UNIQUE impede entregar duas vezes o mesmo aviso.
  - A chave do cliente impede que um clique duplo gere dois resultados.
  - Não existe central de notificações (N01–N04 são feedback nas telas).
- **Transição:** "O que o banco prova, e o que não prova."
- **Fonte:** SQL V1. **Exigência:** Modelagem do BD.

### 18 · BANCO · Integridade × comportamento — 0:25
- **Objetivo:** honestidade técnica.
- **Mensagem:** o banco foi testado estruturalmente; o comportamento depende de uma aplicação que não foi implementada.
- **Artefato:** slide 11 da M3 v1 (`6:2`), simplificado.
- **Texto visível:** SQL importado em MySQL 8.4.11 · 8 testes negativos aprovados · SQL↔MWB: 79 FK sem diferença | Autorização · transações · imutabilidade · idempotência → aplicação.
- **Composição:** duas colunas, a da esquerda com tom verde e a da direita com tom azul.
- **Dinâmica:** nenhuma.
- **Fala:** as evidências são de 13 e 16/10/2026 e não foram reexecutadas; o banco rejeitou duplicidade, FK inválida e CHECK violado.
- **Transição:** "Isso tudo foi construído em três milestones."
- **Fonte:** `testes_estruturais.json`; `RELATORIO_*`. **Exigência:** Modelagem do BD.

### 19 · PROCESSO · O semestre em entregas — 0:40
- **Objetivo:** mostrar o fluxo do semestre.
- **Mensagem:** 190 issues em três ondas, uma por milestone.
- **Artefato:** **gráfico novo de dados** (não é diagrama): colunas semanais de conclusões no quadro, S35 a S48 (`METRICAS_CONSOLIDADAS_SEMESTRE.json`, `semestre.quadro_label.throughput_semanal`), com as faixas M1/M2/M3 e os marcos 08/09, 15/09, 13/10, 20/10, 01/12 e 08/12.
- **Texto visível:** M1 · 70 | M2 · 96 | M3 · 24 | "Kanban no GitLab · semanas em UTC−4".
- **Composição:** gráfico de colunas em `#00567c`, faixas em `#edf5fa`/`#ecf6f0`, rótulos de 28 px.
- **Dinâmica:** as três ondas aparecem uma por vez.
- **Fala:**
  - O cadastro foi feito em lote no início de cada ciclo, e as conclusões se concentram antes de cada apresentação.
  - Picos: S37 com 54 e S42 com 87.
- **Transição:** "Com quais tempos?"
- **Fonte:** GitLab, coleta de 29/11. **Exigência:** métricas do processo (R67 §2 e §8); Processos (5).

### 20 · PROCESSO · As quatro métricas — 0:30
- **Objetivo:** atender Lead Time, Cycle Time, Throughput e WIP.
- **Mensagem:** medimos com a mesma regra nas três milestones.
- **Artefato:** três cartões por milestone (dados no JSON).
- **Texto visível:** M1: Lead Time 14,6 d · Cycle Time 2,3 h | M2: 3,2 d · 1,1 h | M3: 8,3 d · 28,5 h | Semestre: 5,2 d · 1,7 h | "medianas pelo quadro (aceite da equipe)".
- **Composição:** grade 3 + 1, com o cartão "Semestre" em destaque verde.
- **Dinâmica:** nenhuma.
- **Fala:**
  - Lead Time é da criação à conclusão; Cycle Time, do Doing à conclusão.
  - Denominadores: Cycle Time da M1 com 38 de 70 issues, da M2 com 80 de 96.
  - A M3 tem tarefas maiores, de consolidação.
  - Se perguntarem: o slide da M2 mostrava 77/19 por usar semanas em UTC.
- **Transição:** "E o que é oficial?"
- **Fonte:** JSON. **Exigência:** métricas obrigatórias da FS I (R67 §2).

### 21 · PROCESSO · Oficial × quadro e WIP — 0:25
- **Objetivo:** distinguir o fechamento nativo da label e mostrar o WIP.
- **Mensagem:** nada foi fechado oficialmente porque o fechamento vem depois da validação; o WIP ficou dentro do limite.
- **Artefato:** dois blocos ("Fechamento nativo: 0" · "Label Closed: 186 / 190") e uma área em degraus com o WIP máximo diário (S36–S48) e a faixa de referência de 4–6.
- **Texto visível:** Throughput oficial 0 · Lead/Cycle oficiais: indisponíveis | WIP máx. 5 · médio 0,9 · atual 1.
- **Composição:** blocos à esquerda, gráfico de WIP à direita.
- **Dinâmica:** nenhuma.
- **Fala:** R67 §6: a label é o aceite da equipe, e o fechamento ocorre após a validação; Throughput zero não é irregularidade.
- **Transição:** "O que foi difícil."
- **Fonte:** JSON; R67 §6; R70 §5. **Exigência:** métricas; Processos.
- **Pendência:** atualizar após a Monitoria 3 (01/12), se houver fechamentos.

### 22 · ENCERRAMENTO · Dificuldades e aprendizados — 0:45
- **Objetivo:** cumprir os itens obrigatórios com relatos reais.
- **Mensagem:** consistência entre modelos e honestidade sobre os limites.
- **Artefato:** slide 14 da M3 v1 (`6:118`) e aprendizados da M1 S11 e da M2N 19.
- **Texto visível:**
  - DIFICULDADES: regras em restrições · isolamento por rede · cardinalidades entre UML, EER e SQL · classe ≠ tabela.
  - APRENDIZADOS: **[ESPAÇO RESERVADO PARA A EQUIPE]**.
- **Composição:** duas colunas.
- **Dinâmica:** nenhuma.
- **Fala:** dificuldades documentadas; os aprendizados virão dos relatos reais dos integrantes, sem inventar.
- **Transição:** "Voltando à Dona Helena."
- **Fonte:** documentação. **Exigência:** dificuldades e aprendizagem (R67 §8).

### 23 · ENCERRAMENTO · O que entregamos — 0:30
- **Objetivo:** fechar a história e o semestre.
- **Mensagem:** o histórico de Dona Helena continua íntegro, e a especificação está pronta para a implementação.
- **Artefato:** encerramento da M3 v1 (`6:142`).
- **Texto visível:** "Bruno pediu. Carla assumiu. Nada se perdeu." | Requisitos · Protótipo · UML · Banco · Processo | OBRIGADO.
- **Composição:** a grade de encerramento e uma faixa com os cinco entregáveis.
- **Dinâmica:** nenhuma.
- **Fala:** "O produto não está implementado nem homologado; entregamos a especificação documentada para as próximas fases."
- **Transição:** perguntas.
- **Fonte:** M3 v1; RFP §5 (codificação fora do escopo). **Exigência:** encerramento.

## 3. Reserva (fora dos 14:10)

| Reserva | Conteúdo | Origem |
|---|---|---|
| R01–R06 | EER nativos (geral e os cinco temáticos) | M3 v1 `7:43`…`7:88` (já existe) |
| R07–R11 | CL-G, DB-G, UC-G, SQ-G, AT-G | M3 v1 `7:97`…`7:133` (já existe) |
| R12 (novo) | Métricas detalhadas: distribuições p25–p75, denominadores, divergência UTC da M2 | JSON |
| R13 (novo) | Contribuição registrada por integrante (movimentações no quadro) | JSON; usar só se perguntado |
| R14 (novo) | Os 19 artefatos por domínio em mosaico | `entrega/m3-final-2026/img/uml/m2/` |
| R15 (novo) | Capturas estáticas da demonstração (alternativa) | Figma, frames listados no slide 07 |

## 4. Estratégia da demonstração

1. **Versão:** página `Fluxo Final — CORREÇÕES AUDITORIA` (`6223:6270`) do arquivo canônico, seção E06/E07/E16 (`6495:9547`): a mesma da M2, com 10/10 rotas verificadas estruturalmente em 09/11.
   - **Limitação:** essa página está num PR não mesclado (#127/#137) e não é o `Fluxo Final` canônico (`5926:1014`), que não tem os fluxos E06/E07/E16. A decisão final cabe à equipe.
   - O laboratório da M3 (`6480:3326`) é simulação e não deve ser usado.
2. **Link:** o slide-ponte abre o protótipo em `figma.com/proto/tcyj2fkTXei2CJbqaRxqCp?node-id=6223-6364`, com início na T04 semanal.
   - **Atenção:** o botão da M2N apontava para o arquivo **histórico** `ljFSoPfNcvDgZtdR2sHmti`; não reutilizar esse link sem conferir.
3. **Nomes:** os dados de exemplo divergem da narrativa (Juliana → Bruno Lima; Clodoaldo Oliveira). Use a frase-ponte do slide 07, ou a equipe decide adaptar a narrativa (sem editar o protótipo nesta missão).
4. **Ensaio:** cronometrar o roteiro de cliques (meta de 1:15); testar em projetor e em rede da instituição; manter o Figma já aberto e autenticado.
5. **Alternativa:** reserva R15, com 8 capturas estáticas na mesma ordem e um retângulo de realce no elemento que seria clicado; o tempo e a fala não mudam.
6. **Proibido:** clicar fora do roteiro, simular interações não validadas ou afirmar persistência, notificação ou autorização real.

## 5. Distribuição do tempo

| Bloco | Slides | Referência | Proposta |
|---|---|---|---|
| Pitch e proposta de valor | 01–03 | 1:45 | 1:35 |
| Equipe | 04 | 0:30 | 0:30 |
| Produto (atores) | 05 | — | 0:25 |
| Site Map e demonstração | 06–07 | 1:40 | 1:40 |
| Engenharia e UML | 08–11 | 2:00 | 2:00 |
| Banco de dados | 12–18 | 5:20 | 5:10 |
| Métricas consolidadas | 19–21 | 1:40 | 1:35 |
| Dificuldades e aprendizados | 22 | 0:50 | 0:45 |
| Encerramento | 23 | 0:30 | 0:30 |
| **Total** | **23** | **14:15** | **14:10** (margem de 0:50) |

Os 25 s do bloco "Produto" saíram de pitch (10 s), banco (10 s) e métricas e dificuldades (5 s + 5 s). As transições já estão dentro do tempo de cada slide. Se o ensaio passar de 14:30, cortar primeiro o slide 05 (fundindo atores no 03) e a dinâmica do slide 09.

## 6. Placeholders que dependem da equipe

- [APRENDIZADOS REAIS] no slide 22.
- [CONFIRMAR FRASE DE PARTICIPAÇÃO] no slide 04.
- [NOMES: forma abreviada ou completa] no slide 04.
- [VERSÃO DO PROTÓTIPO e LINK] no slide 07.
- [ATUALIZAR MÉTRICAS APÓS 01/12] nos slides 19 a 21.
