# Controle de pendências — Documentação Final M3

**Projeto:** Rede de Apoio a Cuidadores de Idosos · **Entrega:** Milestone 3 (Final), 2026
**Equipe:** David, Ruan, Henrique e Kauã Fernandes
**Atualizado em:** 2026-11-28 (Rodadas 4F.2, 4G, 4G.1, 4H.1, 4H.2, M3-GITLAB-02, 4I, 4J, 4K e 4L)

> 🚧 **A documentação final da M3 permanece EM CONSTRUÇÃO** enquanto houver entregável obrigatório incompleto. Este arquivo é o controle central das pendências, e o [capítulo 24 do `projeto.md`](projeto.md#24-limitações-e-pendências) o resume. Os placeholders `🚧 EM CONSTRUÇÃO` no [`projeto.md`](projeto.md) e no [`README.md`](README.md) indicam onde cada informação deve ser inserida.

## A. Protocolo permanente

1. Informação **comprovada** pode ser documentada, sempre com sua fonte.
2. Informação **obrigatória ainda ausente** recebe o placeholder `🚧 EM CONSTRUÇÃO`, no ponto do documento onde ela deve ficar.
3. Informação não encontrada no repositório é classificada como **evidência não localizada**. Nunca é tratada como atividade comprovadamente não realizada.
4. Não se inventa cliente, assinatura, nota, reunião, avaliação, orçamento, métrica, data ou decisão.
5. Um entregável obrigatório não é substituído por um parágrafo explicando que ele está ausente.
6. Uma pendência só é encerrada com **evidência verificável**. Os IDs são estáveis: uma pendência encerrada mantém o ID, com a situação `RESOLVIDA COM EVIDÊNCIA`.
7. A cada rodada, novas pendências ou bloqueios são relatados ao ChatGPT, que alerta a equipe.

<a id="b-registro-l01l34"></a>

## B. Registro L01–L35

**35 IDs rastreados:** 31 abertos e 4 resolvidos com evidência (L01, L14, L16 e L18). A L35 foi aberta na Rodada 4I. Na Rodada 4J, L22, L24, L28 e L35 avançaram, sem que nenhum critério de conclusão fosse integralmente satisfeito. Na Rodada 4K, a L18 foi resolvida e a L32 avançou. Na Rodada 4L, a L16 foi resolvida, e a L17 passou a incluir a escolha da versão definitiva do protótipo.

A existência de um ID não significa que a atividade não aconteceu: muitas pendências dependem apenas de a equipe **apresentar evidência** de algo que pode já existir fora do repositório.

Tipos usados: EQUIPE, CLIENTE, PROFESSOR/AVA, PESQUISA, REVISÃO TÉCNICA e ACOMPANHAMENTO. Não há responsáveis nem prazos atribuídos, porque as fontes não os registram.

| ID | Item pendente | O que precisa ser feito ou fornecido | Tipo | Evidência necessária | Onde inserir | Situação | Critério de conclusão |
|---|---|---|---|---|---|---|---|
| L01 | Critérios e pontuação oficiais da M3 | Conferir a rubrica oficial | PROFESSOR/AVA | Diretrizes GERAIS §9.1, cópia arquivada (R67) | README, "Objetivo da entrega M3"; [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md) | **RESOLVIDA COM EVIDÊNCIA** (Rodada 4H.1), com a ressalva de que a cópia arquivada pode não refletir alterações posteriores no AVA | Pontuação conferida e registrada com procedência |
| L02 | Datas de monitoria, entrega e avaliação | Confirmar o calendário definitivo | PROFESSOR/AVA | Cronograma (R68): 01/12/2026, 08/12/2026 e 15/12/2026, declarado "não definitivo" | README, "Situação acadêmica"; [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md) | ABERTA — datas conferidas na cópia arquivada; calendário definitivo pendente | Calendário definitivo confirmado no AVA |
| L03 | Homologação acadêmica | Informar se já houve parecer ou nota do professor e apresentar o registro | PROFESSOR/AVA | Parecer, nota ou registro oficial | README, "Situação acadêmica"; [seção 17.1](projeto.md#171-como-ler-as-evidências-uml-capítulos-1720) | ABERTA — comprovação não localizada nas fontes consultadas | Registro oficial vinculado |
| L04 | Material de apresentação anterior pertence à M2 | Ver L29: o roteiro e a primeira versão em HTML da M3 já existem | EQUIPE | Ver L29 | Ver L29 | ABERTA | Encerrada junto com a L29 |
| L05 | PDF e transcrição da aula de UML não versionados | Fornecer o PDF e a transcrição, ou validar o resumo `diretrizes-professor.md` | EQUIPE | Arquivos versionados ou validação registrada | [Capítulo 25](projeto.md#25-referências) | ABERTA | Fonte disponível ou validação registrada |
| L06 | RFP da cliente | Decidir se uma cópia da RFP será versionada no repositório e confirmar a correspondência com o AVA vigente | EQUIPE | RFP localizada na cópia arquivada (R69) | [Capítulo 6](projeto.md#6-usuários-papéis-e-stakeholders); [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md) | ABERTA — RFP **localizada** e registrada; versionamento e confirmação pendentes | Decisão registrada e correspondência confirmada |
| L07 | Dados da cliente e demais stakeholders | Fornecer os dados autorizados da cliente e a lista de stakeholders. A RFP identifica apenas Giulia e o contexto dos cuidadores | CLIENTE | Informação validada com a cliente | [Capítulo 6](projeto.md#6-usuários-papéis-e-stakeholders) | ABERTA | Dados inseridos com fonte; nada presumido |
| L08 | Avaliação da cliente | Informar se a avaliação já ocorreu e apresentar o registro, ou providenciar sua realização | CLIENTE | Registro da avaliação, com data e autoria | README, "Itens fora do `projeto.md`" e "Situação acadêmica" | ABERTA — evidência não localizada nas fontes consultadas | Registro real vinculado |
| L09 | Ressalvas Q01, Q02, Q03, Q04, Q06, Q07, Q08 e Q09 | Decidir cada ressalva, mantendo ou alterando o texto aprovado | EQUIPE | Decisão registrada no GitHub | [Capítulo 11](projeto.md#11-requisitos-funcionais); `caracteristicas_requisitos.md`, seção 7 | ABERTA | Decisão registrada para cada ressalva |
| L10 | Prioridade e estabilidade dos requisitos (D8) | Decidir se haverá classificação e qual critério usar | EQUIPE | Decisão expressa de Kauã registrada no GitHub | [Capítulo 11](projeto.md#11-requisitos-funcionais); `caracteristicas_requisitos.md`, seção 8 | ABERTA | Decisão registrada; classificação só depois dela |
| L11 | Correção dos requisitos (aderência à necessidade da cliente) | Validar o conjunto RF/RNF com a cliente | CLIENTE | Registro da validação, com data | [Capítulo 11](projeto.md#11-requisitos-funcionais) | ABERTA | Validação registrada |
| L12 | Lacunas do inventário e pendências dos casos de uso | Decidir cada lacuna da seção 21.5 e as pendências por caso | EQUIPE | Decisões registradas | [Seção 21.5](projeto.md#215-lacunas-a-esclarecer-antes-da-especificação-completa) | ABERTA | Lacunas decididas; mudanças de fonte por PR próprio |
| L13 | Permissões de operações não explícitas na matriz | Definir quem pode operar plantões, tarefas, compromissos, medicamentos, consultas e T16 | EQUIPE | Regra registrada no GitHub | [Seção 21.7](projeto.md#217-especificação-formal--domínio-b-organização-dos-cuidados) | ABERTA | Regra de permissão registrada |
| L14 | Critérios não declarados na U-02 e na U-08 | Declarar `US-036 CA2` (U-02) e `US-007 CA1` (U-08) no campo "Critérios utilizados" | REVISÃO TÉCNICA | Alteração da seção 21.6 na Rodada 4F.2 (PR #140) | [Seção 21.6](projeto.md#216-especificação-formal--domínio-a-pessoas-identidade-e-rede) | **RESOLVIDA COM EVIDÊNCIA** | Os dois campos declaram todos os critérios citados (verificação automática) |
| L15 | Sistemas similares, viabilidade e suposições de negócio. Subitens: **L15-A** sistemas similares; **L15-B** estudo de viabilidade; **L15-C** suposições de negócio | **L15-A:** validar a comparação com os três sistemas. **L15-B:** fornecer dados econômicos reais ou decidir pelo tratamento qualitativo; revisão de segurança e LGPD; validar o estudo. **L15-C:** fornecer as suposições de negócio e de operação | PESQUISA | Fontes oficiais legíveis; dados econômicos com fonte; decisões e validação da equipe | [Capítulos 7](projeto.md#7-abrangência-e-sistemas-similares), [8](projeto.md#8-suposições-e-dependências) e [9](projeto.md#9-estudo-de-viabilidade) | ABERTA — **L15-A parcial** (3 de 3 sistemas comparados com fonte oficial; aguarda validação da equipe); **L15-B parcial** (técnica, operacional e legal documentadas; econômica sem dados); **L15-C aberta** | Os três subitens encerrados com fontes e validação; a L15 só é resolvida quando todos estiverem resolvidos |
| L16 | Conferência do Figma atual | Conferir o snapshot de 09/10/2026 contra o Figma atual, inclusive após o PR #127 | REVISÃO TÉCNICA | Registro da conferência ou nova exportação datada | [Seção 14.7](projeto.md#147-conferência-do-protótipo-com-o-figma-atual-rodada-4l) | **RESOLVIDA COM EVIDÊNCIA** (Rodada 4L): 26 frames conferidos pixel a pixel; 15 versões atuais exportadas | Conferência registrada |
| L17 | Divergências do protótipo | Decidir a versão definitiva do protótipo (A, B ou C, seção 14.7), N03, telas de US-012/US-013, `SCREEN_STATES.md`, transições e "TARGET" | REVISÃO TÉCNICA | Decisões registradas | [Seção 15.6](projeto.md#156-limitações-e-divergências) | ABERTA | Divergências decididas |
| L18 | Capturas UML históricas | Gerar capturas ou exportações do estado atual dos diagramas | REVISÃO TÉCNICA | Imagens datadas do estado atual | [Seção 17.1](projeto.md#171-como-ler-as-evidências-uml-capítulos-1720); [MANIFESTO_ENTREGA_ACADEMICA.md](MANIFESTO_ENTREGA_ACADEMICA.md) | **RESOLVIDA COM EVIDÊNCIA** (Rodada 4K): 6 pranchas gerais e 19 diagramas da M2 exportados do Figma em 28/11/2026, em `img/uml/` | Evidência atual vinculada |
| L19 | Máquina de estados (D2) | Decidir se será criada ou registrada como não aplicável | EQUIPE | Decisão registrada, confrontada com o AVA | [Seção 17.3](projeto.md#173-outros-diagramas-de-atividades-e-máquinas-de-estados) | ABERTA | Decisão registrada |
| L20 | Pendências declaradas pelas fontes UML | Revisar projetor, cobertura do UC-G, 409/idempotência, classes omitidas e AUD-M2-013 | REVISÃO TÉCNICA | Revisão registrada | [Seção 17.1](projeto.md#171-como-ler-as-evidências-uml-capítulos-1720) | ABERTA | Revisão registrada |
| L21 | Integridade estrutural não comprova comportamento | Registrar apenas; exige testes de aplicação, fora do escopo documental | ACOMPANHAMENTO | — | [Seção 16.1](projeto.md#161-modelo-físico) | ABERTA (acompanhamento) | Fora do escopo desta entrega |
| L22 | Dicionário de dados e PR #126 | Decidir se o dicionário preliminar será atualizado ou aposentado; decidir sobre o PR #126 | EQUIPE | Decisões registradas | [Seção 16.5](projeto.md#165-limitações-e-pendências); [DICIONARIO_DE_DADOS_V1.md](DICIONARIO_DE_DADOS_V1.md) | ABERTA — **conferência contra o SQL concluída** (Rodada 4J: dicionário físico das 34 tabelas e divergências registradas); decisões pendentes | Decisões registradas |
| L23 | Revalidação das cardinalidades e projetor | Revisar as cardinalidades e a leitura dos diagramas | REVISÃO TÉCNICA | Revisão independente ou parecer docente | [Seção 16.5](projeto.md#165-limitações-e-pendências) | ABERTA | Revisão registrada |
| L24 | Rastreabilidade classe, tabela e componente | Aprovar os vínculos consolidados; decidir o vínculo caso → classe item a item, o PR #126 e as 4 tabelas sem classe | EQUIPE | Matriz aprovada com fontes | [Seção 22.9](projeto.md#229-cobertura-e-lacunas-ponta-a-ponta); [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md) | ABERTA — **vínculos consolidados com fonte** (Rodada 4J); aprovação pendente | Vínculos aprovados com fonte explícita |
| L25 | Regularização acadêmica das 24 issues no GitLab | **Coleta concluída** (M3-GITLAB-01, 28/11/2026; ver [RASTREABILIDADE_GITLAB_M3.md](RASTREABILIDADE_GITLAB_M3.md)). **Regularização pendente:** cada integrante publica comentários com links das entregas, obtém o parecer do revisor e completa os checklists; Kauã atribui e movimenta as #274–#278; a equipe pede ao professor esclarecimento sobre a criação concentrada pela conta de Kauã (decisão operacional do Manual V2 × RFP §7). Não alterar autoria nem inventar movimentações | EQUIPE / PROFESSOR/AVA | Comentários, pareceres e checklists no GitLab; esclarecimento do professor | [Capítulo 10](projeto.md#10-metodologia-kanban); [RASTREABILIDADE_GITLAB_M3.md](RASTREABILIDADE_GITLAB_M3.md) | ABERTA — **coleta de evidências concluída**; regularização acadêmica pendente | Tarefas regularizadas e validadas; criação concentrada esclarecida |
| L26 | Métricas oficiais que dependem de fechamento nativo | **Disponíveis (28/11/2026):** Throughput por fechamento nativo = 0, WIP atual 1, WIP máximo reconstruído 5 e indicadores auxiliares pela label `Closed`. **Aguardam fechamento nativo:** Lead Time e Cycle Time oficiais. Recalcular por nova coleta somente leitura depois dos fechamentos | EQUIPE | Fechamentos nativos das tarefas validadas | [Capítulo 23](projeto.md#23-processos-e-métricas) | ABERTA — **métricas disponíveis calculadas**; Lead Time e Cycle Time aguardam fechamento nativo | Métricas oficiais recalculadas com fonte e data |
| L27 | Capítulos pendentes ou parciais | Encerrar as pendências de origem (L06, L07, L15, L24, L25, L26 e as do capítulo 25) | ACOMPANHAMENTO | Ver as pendências de origem | [README](README.md#índice-e-situação-das-seções) | ABERTA | Capítulos atualizados com fontes |
| L28 | Matrizes de rastreabilidade parciais | Ver L24 | ACOMPANHAMENTO | Ver L24 | [Capítulo 22](projeto.md#22-matrizes-de-rastreabilidade) | ABERTA — avança com a L24 (matriz técnica, Rodada 4J) | Encerrada junto com a L24 |
| L29 | Apresentação final da M3 | Produzir os slides definitivos a partir do roteiro, no formato exigido: modelagem do banco de dados, 10 a 15 minutos, com descrição do produto, equipe, métricas, dificuldades e aprendizagem (R67 §8 e §8.3) | EQUIPE | Arquivo ou link da apresentação | README, "Itens fora do `projeto.md`"; [APRESENTACAO_FINAL_M3_ROTEIRO.md](APRESENTACAO_FINAL_M3_ROTEIRO.md) | ABERTA — roteiro e primeira versão visual em HTML ([APRESENTACAO_FINAL_M3.html](APRESENTACAO_FINAL_M3.html)) produzidos; falta reconstruí-la na identidade visual e na dinâmica da M2, levar as métricas do capítulo 23 aos slides 10 e 11, ensaiar e obter a aprovação da equipe | Slides definitivos vinculados |
| L30 | Autoavaliação/avaliação 360° coletiva | A equipe preenche a autoavaliação/avaliação 360° **coletiva** da M3, refletindo aprendizagem, dificuldades e participação de cada membro (R67 §9) | EQUIPE | Avaliação 360° coletiva preenchida | README, "Itens fora do `projeto.md`" | ABERTA — não localizada nas fontes consultadas | Avaliação 360° coletiva vinculada |
| L31 | Avaliação da cliente (entregável) | Ver L08 | CLIENTE | Ver L08 | Ver L08 | ABERTA | Encerrada junto com a L08 |
| L32 | Materiais editáveis e imagens | Decidir o formato editável de entrega (D6) | EQUIPE | Decisão registrada | README, "Itens fora do `projeto.md`"; [MANIFESTO_ENTREGA_ACADEMICA.md](MANIFESTO_ENTREGA_ACADEMICA.md) | ABERTA — **`img/` e `arquivos/` criados** (Rodada 4K, 66 arquivos com SHA-256); decisão D6 pendente | Arquivos versionados no formato decidido |
| L33 | Licença do projeto (D10) | Decidir a licença, os titulares e o ano, ou registrar que não haverá licença aberta | EQUIPE | Decisão registrada | README, "Itens fora do `projeto.md`" | ABERTA | Decisão registrada; `LICENSE` só depois dela |
| L34 | Issue #135 (vulnerabilidades na CI) | Acompanhar; fora do escopo documental | ACOMPANHAMENTO | — | — | ABERTA (acompanhamento) | Fora do escopo desta entrega |
| L35 | Identificação completa da equipe | Cada integrante confirma o próprio nome completo; os nomes de exibição do GitLab já estão no README | EQUIPE | Confirmação dos próprios integrantes | [README](README.md#equipe); [projeto.md](projeto.md) (cabeçalho) | ABERTA — nomes de exibição do GitLab registrados (Rodada 4J); confirmação pendente | Nomes completos confirmados |

## C. Lista prática para a equipe

A ordem segue o impacto nos entregáveis obrigatórios, conforme a pontuação conferida nas Diretrizes GERAIS (R67, [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md)), sem inventar critérios.

### P0 — Bloqueadores de entregáveis obrigatórios

1. **L02 — Calendário:** confirmar o calendário definitivo (a cópia arquivada o declara não definitivo). A L01 foi resolvida.
2. **L08 / L31 — Avaliação da cliente:** registro, se já ocorreu, ou sua realização.
3. **L29 / L04 — Apresentação final da M3:** roteiro e versão HTML existem; falta a versão definitiva na identidade visual da M2, com as métricas, o ensaio e a aprovação.
4. **L30 — Autoavaliação:** avaliação 360° coletiva da M3.
5. **L06, L07 — Cliente e RFP:** decisão sobre o versionamento da RFP, já localizada, e dados autorizados da cliente e stakeholders.
6. **L25 — GitLab:** coleta concluída; falta a regularização acadêmica das tarefas (comentários, pareceres, checklists, #274–#278) e o esclarecimento do professor sobre a criação concentrada.

### P1 — Insumos e decisões necessários

1. **L10 — Priorização e estabilidade (D8):** decisão de Kauã.
2. **L09, L11 — Requisitos:** decisões das ressalvas e validação com a cliente.
3. **L12, L13 — Casos de uso e permissões:** decisões das lacunas e das regras de permissão.
4. **L15 — Capítulos 7, 8 e 9:** validação da comparação com os três sistemas (L15-A); dados econômicos e revisão de LGPD (L15-B); suposições de negócio (L15-C).
5. **L26 — GitLab:** Lead Time e Cycle Time oficiais aguardam fechamentos nativos; as demais métricas já estão no capítulo 23.
6. **L16, L17 — Protótipo:** conferência do Figma e decisões das divergências.
7. **L19, L20, L32 — UML:** decisão sobre máquina de estados, revisões e formato editável. A L18 foi resolvida na Rodada 4K.
8. **L22, L24, L28 — Banco e rastreabilidade:** conferência do dicionário, PR #126 e vínculos classe/tabela.
9. **L27 — Capítulos pendentes:** consequência das pendências acima.

### P2 — Complementos e acompanhamento

1. **L05 — Referências:** material de aula e padrão bibliográfico.
2. **L23 — Revisão de cardinalidades e leitura em projetor.**
3. **L03 — Homologação acadêmica:** acompanhar e vincular o registro oficial, quando existir.
4. **L33 — Licença.**
5. **L35 — Identificação completa da equipe.**
6. **L21, L34 — Fora do escopo documental:** testes de aplicação e issue #135.

## D. Checklist de fechamento

Os checkboxes começam desmarcados e só são marcados com comprovação real. "Validação" inclui a auditoria do ChatGPT.

| ID | Informação recebida | Fonte verificada | Documento atualizado | Evidência vinculada | Validação necessária realizada | ChatGPT informado para auditoria |
|---|---|---|---|---|---|---|
| L01 | [x] (cópia arquivada do AVA) | [x] | [x] | [x] (R67, `FONTES_ACADEMICAS_AVA_M3.md`) | [ ] (aguarda auditoria) | [ ] |
| L02 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L03 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L04 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L05 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L06 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L07 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L08 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L09 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L10 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L11 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L12 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L13 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L14 | — (correção interna) | [x] | [x] | [x] (seção 21.6, Rodada 4F.2) | [ ] (aguarda auditoria) | [ ] |
| L15 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L16 | [x] (exportação de leitura do Figma, 28/11/2026) | [x] | [x] (seção 14.7) | [x] (`img/prototipo/atual-2026-11-28/`) | [ ] (aguarda auditoria) | [ ] |
| L17 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L18 | [x] (exportação de leitura do Figma, 28/11/2026) | [x] | [x] (seção 17.1; manifesto) | [x] (`img/uml/`) | [ ] (aguarda auditoria) | [ ] |
| L19 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L20 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L21 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L22 | [x] (SQL e extração do MySQL) | [x] | [x] (DICIONARIO_DE_DADOS_V1.md; seção 16.5) | [x] | [ ] (decisões da equipe) | [ ] |
| L23 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L24 | [x] (especificação UML, PR #126, COMPONENT_MAP) | [x] | [x] (MATRIZ_RASTREABILIDADE_TECNICA.md; seção 22.10) | [x] | [ ] (aprovação da equipe) | [ ] |
| L25 | [x] (coleta GET, 28/11/2026) | [x] | [x] (capítulo 10; RASTREABILIDADE_GITLAB_M3.md) | [x] (links das issues) | [ ] (regularização pela equipe) | [ ] |
| L26 | [x] (coleta GET, 28/11/2026) | [x] | [x] (capítulo 23) | [x] (eventos de label e de estado) | [ ] (aguarda fechamentos nativos) | [ ] |
| L27 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L28 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L29 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L30 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L31 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L32 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L33 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L34 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L35 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

## E. Pendências por natureza

Cada ID aparece uma vez, pela natureza principal da providência. A classificação não altera as situações do registro B.

**Preparar a entrega não depende de todas as pendências.** O material pode ser montado e apresentado com os placeholders atuais. Homologação ou nota do professor (L03) não é pré-condição para preparar o que será apresentado a ele.

| Natureza | IDs | Qtd. | Providência |
|---|---|---:|---|
| Conteúdo documental produzido (resolvidas com evidência) | L01, L14, L16, L18 | 4 | — |
| Revisões técnicas restantes | L20, L23, L27 | 3 | Revisões UML e de cardinalidades; atualizar capítulos conforme as demais pendências fecharem |
| Decisões da equipe | L05, L06, L09, L10, L12, L13, L15, L17, L19, L22, L24, L25, L26, L28, L30, L32, L33, L35 | 18 | Decidir, fornecer material e registrar no GitHub ou no GitLab; L25 e L26 incluem a regularização e os fechamentos nativos |
| Informações da cliente | L07, L08, L11, L31 | 4 | Dados autorizados, avaliação e validação dos requisitos |
| Decisões do professor | L02, L03 | 2 | Calendário definitivo e registro oficial; a L25 também depende de esclarecimento do professor |
| Trabalho da apresentação | L29, L04 | 2 | Missão própria, na identidade visual e na dinâmica aprovadas na M2 |
| Fora do escopo da FS I | L21, L34 | 2 | Testes de aplicação e vulnerabilidades da CI; só acompanhamento |
| **Total** | | **35** | |
