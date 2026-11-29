# Controle de pendências — Documentação Final M3

**Projeto:** Rede de Apoio a Cuidadores de Idosos · **Entrega:** Milestone 3 (Final), 2026
**Equipe:** David, Ruan, Henrique e Kauã Fernandes
**Atualizado em:** 2026-11-29 (Rodadas 4F.2, 4G, 4G.1, 4H.1, 4H.2, M3-GITLAB-02, 4I, 4J, 4K, 4L e 4M)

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

**35 IDs rastreados:** 31 abertos e 4 resolvidos com evidência (L01, L14, L16 e L18). A L35 foi aberta na Rodada 4I. Na Rodada 4J, L22, L24, L28 e L35 avançaram, sem que nenhum critério de conclusão fosse integralmente satisfeito. Na Rodada 4K, a L18 foi resolvida e a L32 avançou. Na Rodada 4L, a L16 foi resolvida, e a L17 passou a incluir a escolha da versão definitiva do protótipo. Na Rodada 4M, L04, L25, L26 e L29 foram atualizadas com as evidências produzidas desde a 4L (apresentação consolidada e métricas do semestre), nenhuma pendência foi encerrada e todas receberam classificação operacional ([seção F](#f-classificação-operacional-rodada-4m)).

A existência de um ID não significa que a atividade não aconteceu: muitas pendências dependem apenas de a equipe **apresentar evidência** de algo que pode já existir fora do repositório.

Tipos usados: EQUIPE, CLIENTE, PROFESSOR/AVA, PESQUISA, REVISÃO TÉCNICA e ACOMPANHAMENTO. Não há responsáveis nem prazos atribuídos, porque as fontes não os registram.

| ID | Item pendente | O que precisa ser feito ou fornecido | Tipo | Evidência necessária | Onde inserir | Situação | Critério de conclusão |
|---|---|---|---|---|---|---|---|
| L01 | Critérios e pontuação oficiais da M3 | Conferir a rubrica oficial | PROFESSOR/AVA | Diretrizes GERAIS §9.1, cópia arquivada (R67) | README, "Objetivo da entrega M3"; [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md) | **RESOLVIDA COM EVIDÊNCIA** (Rodada 4H.1), com a ressalva de que a cópia arquivada pode não refletir alterações posteriores no AVA | Pontuação conferida e registrada com procedência |
| L02 | Datas de monitoria, entrega e avaliação | Confirmar o calendário definitivo | PROFESSOR/AVA | Cronograma (R68): 01/12/2026, 08/12/2026 e 15/12/2026, declarado "não definitivo" | README, "Situação acadêmica"; [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md) | ABERTA — datas conferidas na cópia arquivada; calendário definitivo pendente | Calendário definitivo confirmado no AVA |
| L03 | Homologação acadêmica | Informar se já houve parecer ou nota do professor e apresentar o registro | PROFESSOR/AVA | Parecer, nota ou registro oficial | README, "Situação acadêmica"; [seção 17.1](projeto.md#171-como-ler-as-evidências-uml-capítulos-1720) | ABERTA — comprovação não localizada nas fontes consultadas | Registro oficial vinculado |
| L04 | Material de apresentação anterior pertence à M2 | Ver L29: o roteiro e a primeira versão em HTML da M3 já existem | EQUIPE | Ver L29 | Ver L29 | ABERTA — **condição de fato superada** (Rodada 4M): já existe a apresentação consolidada da M3 (ver L29); pelo critério original, encerra junto com a L29 | Encerrada junto com a L29 |
| L05 | PDF e transcrição da aula de UML não versionados | Fornecer o PDF e a transcrição, ou validar o resumo `diretrizes-professor.md` | EQUIPE | Arquivos versionados ou validação registrada | [Capítulo 25](projeto.md#25-referências); [revisão técnica, seção 1](REVISAO_TECNICA_UML_E_BANCO_M3.md#1-fontes-e-orientação-acadêmica-l05) | ABERTA — **parcialmente atendida** (Rodada 4N): a fonte original, "UML — Modelagem do Sistema" (Unidade 4, IFRO 2026/2), foi recuperada pelo ChatGPT, que verificou as seções 1, 5.5, 6.2 e 7; continua indisponível no ambiente local dos agentes e não versionada; divergências com o resumo registradas | Fonte disponível ou validação registrada |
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
| L19 | Máquina de estados (D2) | Decidir se será criada ou registrada como não aplicável | EQUIPE | Decisão registrada, confrontada com o AVA | [Seção 17.3](projeto.md#173-outros-diagramas-de-atividades-e-máquinas-de-estados); [revisão técnica, seção 4](REVISAO_TECNICA_UML_E_BANCO_M3.md#4-máquinas-de-estados-l19) | ABERTA — **fundamentação concluída** (Rodada 4N): 6 classes com atributo de status, situação ou estado; recomendação de máquinas para troca e tarefa e, após decisão do evento CONCLUIDO, plantão; "não aplicável" genérico não recomendado; decisão da equipe pendente | Decisão registrada |
| L20 | Pendências declaradas pelas fontes UML | Revisar projetor, cobertura do UC-G, 409/idempotência, classes omitidas e AUD-M2-013 | REVISÃO TÉCNICA | Revisão registrada | [Seção 17.1](projeto.md#171-como-ler-as-evidências-uml-capítulos-1720); [revisão técnica, seção 3](REVISAO_TECNICA_UML_E_BANCO_M3.md#3-revisão-uml-l20) | ABERTA — **revisão técnica registrada** (Rodada 4N): UC-G, CL-G, SQ-G e AT-G sem erro no que está desenhado; lacunas R4N-05, R4N-06 e R4N-08; AUD-M2-013 configurado, mas sem navegação testada; faltam leitura em projetor e validação da equipe | Revisão registrada |
| L21 | Integridade estrutural não comprova comportamento | Registrar apenas; exige testes de aplicação, fora do escopo documental | ACOMPANHAMENTO | — | [Seção 16.1](projeto.md#161-modelo-físico) | ABERTA (acompanhamento) | Fora do escopo desta entrega |
| L22 | Dicionário de dados e PR #126 | Decidir se o dicionário preliminar será atualizado ou aposentado; decidir sobre o PR #126 | EQUIPE | Decisões registradas | [Seção 16.5](projeto.md#165-limitações-e-pendências); [DICIONARIO_DE_DADOS_V1.md](DICIONARIO_DE_DADOS_V1.md) | ABERTA — **conferência contra o SQL concluída** (Rodada 4J: dicionário físico das 34 tabelas e divergências registradas); decisões pendentes; insumo da Rodada 4N na [seção 7 da revisão técnica](REVISAO_TECNICA_UML_E_BANCO_M3.md#7-insumos-novos-para-decisões) | Decisões registradas |
| L23 | Revalidação das cardinalidades e projetor | Revisar as cardinalidades e a leitura dos diagramas | REVISÃO TÉCNICA | Revisão independente ou parecer docente | [Seção 16.5](projeto.md#165-limitações-e-pendências); [revisão técnica, seção 5](REVISAO_TECNICA_UML_E_BANCO_M3.md#5-revalidação-das-79-chaves-estrangeiras-l23) | ABERTA — **revalidação das cardinalidades concluída** (Rodada 4N): 79/79 FKs SQL = `.mwb`; 44 conformes, 35 omissões didáticas justificadas, 0 divergência, 0 erro de modelagem; falta a leitura dos diagramas em projetor | Revisão registrada |
| L24 | Rastreabilidade classe, tabela e componente | Aprovar os vínculos consolidados; decidir o vínculo caso → classe item a item, o PR #126 e as 4 tabelas sem classe | EQUIPE | Matriz aprovada com fontes | [Seção 22.9](projeto.md#229-cobertura-e-lacunas-ponta-a-ponta); [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md) | ABERTA — **vínculos consolidados com fonte** (Rodada 4J); aprovação pendente; correspondência FK ↔ associação (24/24) na [revisão técnica](REVISAO_TECNICA_UML_E_BANCO_M3.md#7-insumos-novos-para-decisões) | Vínculos aprovados com fonte explícita |
| L25 | Regularização acadêmica das 24 issues no GitLab | **Coleta concluída** (M3-GITLAB-01, 28/11/2026; ver [RASTREABILIDADE_GITLAB_M3.md](RASTREABILIDADE_GITLAB_M3.md)). **Regularização pendente:** cada integrante publica comentários com links das entregas, obtém o parecer do revisor e completa os checklists; Kauã atribui e movimenta as #274–#278; a equipe pede ao professor esclarecimento sobre a criação concentrada pela conta de Kauã (decisão operacional do Manual V2 × RFP §7). Não alterar autoria nem inventar movimentações | EQUIPE / PROFESSOR/AVA | Comentários, pareceres e checklists no GitLab; esclarecimento do professor | [Capítulo 10](projeto.md#10-metodologia-kanban); [RASTREABILIDADE_GITLAB_M3.md](RASTREABILIDADE_GITLAB_M3.md) | ABERTA — **coleta de evidências concluída**; regularização acadêmica pendente. Rodada 4M: visão do semestre na seção 10.6 (autoria distribuída na M1 e concentrada numa conta na M2 e na M3; nenhum comentário de usuário nas 190 issues) | Tarefas regularizadas e validadas; criação concentrada esclarecida |
| L26 | Métricas oficiais que dependem de fechamento nativo | **Disponíveis (coleta consolidada de 29/11/2026, capítulo 23, seções 23.6–23.10):** 190 issues, 186 com label `Closed`, 0 fechadas; 1 fechamento revertido (#34); Throughput por fechamentos definitivos = 0 (convenção operacional da equipe, não determinada pelo professor); indicadores auxiliares com denominadores (Lead Time 186; Cycle Time 138 de 186); WIP máximo 5, médio 0,90, atual 1. **Aguardam fechamento definitivo:** Lead Time e Cycle Time oficiais | EQUIPE / PROFESSOR/AVA | Fechamentos nativos definitivos das tarefas validadas | [Capítulo 23](projeto.md#23-processos-e-métricas) | ABERTA — **métricas do semestre calculadas**; Lead Time e Cycle Time oficiais aguardam fechamento definitivo | Métricas oficiais recalculadas com fonte e data |
| L27 | Capítulos pendentes ou parciais | Encerrar as pendências de origem (L06, L07, L15, L24, L25, L26 e as do capítulo 25) | ACOMPANHAMENTO | Ver as pendências de origem | [README](README.md#índice-e-situação-das-seções) | ABERTA | Capítulos atualizados com fontes |
| L28 | Matrizes de rastreabilidade parciais | Ver L24 | ACOMPANHAMENTO | Ver L24 | [Capítulo 22](projeto.md#22-matrizes-de-rastreabilidade) | ABERTA — avança com a L24 (matriz técnica, Rodada 4J) | Encerrada junto com a L24 |
| L29 | Apresentação final da M3 | Validar a apresentação consolidada: ensaio cronometrado, teste em projetor, aprendizados reais da equipe no slide 22, decisão da versão do protótipo usada na demonstração (L17) e aprovação da equipe. Formato exigido: modelagem do banco de dados, 10 a 15 minutos, com descrição do produto, equipe, métricas, dificuldades e aprendizagem (R67 §8 e §8.3) | EQUIPE | Registro do ensaio (tempo), do teste em projetor e da aprovação; aprendizados fornecidos pelos integrantes | README, "Itens fora do `projeto.md`"; [slides e notas](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/01-apresentacoes/m3-final-consolidada/TEXTOS_E_NOTAS.md) | ABERTA — **apresentação consolidada construída** (Rodada 4M): Figma [`Zd6KzeEU816Hubpjvr9nX3`, página `13:2`](https://www.figma.com/design/Zd6KzeEU816Hubpjvr9nX3/?node-id=13-2), 23 slides e 15 de reserva, 14:10 planejados, apresentador único Henrique Bonatto, [roteiro integral](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/05-roteiros/ROTEIRO_HENRIQUE_M3_FINAL.md), métricas do semestre e demonstração com plano B. Ferramenta privada de ensaio aprovada pelo ChatGPT para computador (não publicada, porque contém fotos). Limitações: sem ensaio, sem teste em projetor, navegação do protótipo conferida só estruturalmente, aprendizados ausentes, responsividade limitada em celulares, sem homologação. O roteiro e o HTML de 12 slides desta pasta são históricos | Ensaio dentro de 10–15 min, teste em projetor, aprendizados incorporados e aprovação da equipe registrados |
| L30 | Autoavaliação/avaliação 360° coletiva | A equipe preenche a autoavaliação/avaliação 360° **coletiva** da M3, refletindo aprendizagem, dificuldades e participação de cada membro (R67 §9) | EQUIPE | Avaliação 360° coletiva preenchida | README, "Itens fora do `projeto.md`" | ABERTA — não localizada nas fontes consultadas | Avaliação 360° coletiva vinculada |
| L31 | Avaliação da cliente (entregável) | Ver L08 | CLIENTE | Ver L08 | Ver L08 | ABERTA | Encerrada junto com a L08 |
| L32 | Materiais editáveis e imagens | Decidir o formato editável de entrega (D6) | EQUIPE | Decisão registrada | README, "Itens fora do `projeto.md`"; [MANIFESTO_ENTREGA_ACADEMICA.md](MANIFESTO_ENTREGA_ACADEMICA.md) | ABERTA — **`img/` e `arquivos/` criados** (Rodada 4K, 66 arquivos com SHA-256); decisão D6 pendente; insumo da Rodada 4N na [revisão técnica](REVISAO_TECNICA_UML_E_BANCO_M3.md#7-insumos-novos-para-decisões) | Arquivos versionados no formato decidido |
| L33 | Licença do projeto (D10) | Decidir a licença, os titulares e o ano, ou registrar que não haverá licença aberta | EQUIPE | Decisão registrada | README, "Itens fora do `projeto.md`" | ABERTA | Decisão registrada; `LICENSE` só depois dela |
| L34 | Issue #135 (vulnerabilidades na CI) | Acompanhar; fora do escopo documental | ACOMPANHAMENTO | — | — | ABERTA (acompanhamento) | Fora do escopo desta entrega |
| L35 | Identificação completa da equipe | Cada integrante confirma o próprio nome completo; os nomes de exibição do GitLab já estão no README | EQUIPE | Confirmação dos próprios integrantes | [README](README.md#equipe); [projeto.md](projeto.md) (cabeçalho) | ABERTA — nomes de exibição do GitLab registrados (Rodada 4J); confirmação pendente | Nomes completos confirmados |

## C. Lista prática para a equipe

A ordem segue o impacto nos entregáveis obrigatórios, conforme a pontuação conferida nas Diretrizes GERAIS (R67, [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md)), sem inventar critérios.

### P0 — Bloqueadores de entregáveis obrigatórios

1. **L02 — Calendário:** confirmar o calendário definitivo (a cópia arquivada o declara não definitivo). A L01 foi resolvida.
2. **L08 / L31 — Avaliação da cliente:** registro, se já ocorreu, ou sua realização.
3. **L29 / L04 — Apresentação final da M3:** apresentação consolidada construída (23 slides, 14:10 planejados, roteiro integral); faltam ensaio, teste em projetor, aprendizados reais e aprovação da equipe.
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
| L05 | [x] (orientações verificadas pelo ChatGPT) | [ ] (original fora do ambiente local) | [x] (revisão técnica, seção 1) | [ ] | [ ] | [ ] |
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
| L19 | [x] (CHECKs do SQL, CL-0x, decisões DB) | [x] | [x] (revisão técnica, seção 4) | [x] | [ ] (decisão da equipe) | [ ] |
| L20 | [x] (Figma lido em 29/11; especificações) | [x] | [x] (revisão técnica, seção 3) | [x] | [ ] (projetor; equipe) | [ ] |
| L21 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L22 | [x] (SQL e extração do MySQL) | [x] | [x] (DICIONARIO_DE_DADOS_V1.md; seção 16.5) | [x] | [ ] (decisões da equipe) | [ ] |
| L23 | [x] (SQL, `.mwb`, recortes DB, slides, CL) | [x] | [x] (revisão técnica, seção 5) | [x] | [ ] (projetor) | [ ] |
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
| Validação da apresentação | L29, L04 | 2 | Apresentação construída; ensaio, projetor, aprendizados e aprovação pela equipe |
| Fora do escopo da FS I | L21, L34 | 2 | Testes de aplicação e vulnerabilidades da CI; só acompanhamento |
| **Total** | | **35** | |

<a id="f-classificação-operacional-rodada-4m"></a>

## F. Classificação operacional (Rodada 4M)

Categorias:

- **A** — resolvida com evidência;
- **B** — executável tecnicamente pelos agentes;
- **C** — depende de decisão da equipe;
- **D** — depende de informação da equipe;
- **E** — depende da cliente;
- **F** — depende do professor ou do AVA;
- **G** — acompanhamento ou fora do escopo.

Quando há duas categorias, a primeira é a principal. A prioridade segue o impacto na rubrica (R67 §9.1):

- **P0** afeta um item da rubrica com entregável ausente ou risco antes da apresentação;
- **P1** completa a conformidade documental;
- **P2** é complemento ou acompanhamento.

Nenhum responsável ou prazo foi atribuído.

| ID | Cat. | Próxima ação concreta | Evidência necessária | Dependências | Critério de conclusão | Impacto | Prior. |
|---|---|---|---|---|---|---|---|
| L01 | A | — | R67 §9.1 conferida | — | Concluído | Todos | — |
| L02 | F | Confirmar no AVA as datas da Monitoria 3 (01/12), da entrega (08/12) e da avaliação (15/12), que vêm do cronograma arquivado | Calendário definitivo | Professor/AVA | Calendário confirmado | Todos | P0 |
| L03 | F · G | Vincular parecer ou nota quando existir; não é pré-condição para entregar | Registro oficial | Professor | Registro vinculado | Todos | P2 |
| L04 | C | Encerrar junto com a L29 | Ver L29 | L29 | L29 encerrada | Apresentação | P0 |
| L05 | D | A equipe fornece o PDF e a transcrição da aula de UML ou valida o resumo `diretrizes-professor.md`; a busca nas fontes autorizadas (repositório e AVA arquivado) já foi feita sem resultado | Arquivos versionados ou validação registrada | Equipe | Fonte disponível ou validação registrada | UML, Documentação | P2 |
| L06 | C · F | Decidir se a RFP será versionada no repositório e confirmar a correspondência com o AVA vigente | Decisão registrada | Equipe; AVA | Decisão e correspondência registradas | Documentação, Cliente | P1 |
| L07 | E | Obter os dados autorizados da cliente e dos stakeholders | Informação validada com a cliente | Cliente; equipe como intermediária | Dados inseridos com fonte | Documentação | P1 |
| L08 | E | Informar se a avaliação da cliente ocorreu e vincular o registro, ou realizá-la | Registro com data e autoria | Cliente | Registro vinculado | Cliente (5) | P0 |
| L09 | C | Decidir as ressalvas Q01–Q04 e Q06–Q09 (pauta, seção G) | Decisão registrada no GitHub | Equipe | Decisão por ressalva | Documentação | P1 |
| L10 | C | Decidir se haverá priorização e estabilidade e com qual critério (D8) | Decisão expressa de Kauã | Equipe | Decisão registrada | Documentação | P1 |
| L11 | E | Validar o conjunto RF/RNF com a cliente | Registro da validação | Cliente | Validação registrada | Documentação, Cliente | P1 |
| L12 | C | Decidir as 8 lacunas da seção 21.5 | Decisões registradas | Equipe | Lacunas decididas | Documentação, UML | P1 |
| L13 | C | Definir as permissões de plantões, tarefas, compromissos, medicamentos, consultas e T16 | Regra registrada | Equipe | Regra registrada | Documentação | P1 |
| L14 | A | — | Seção 21.6 | — | Concluído | Documentação | — |
| L15 | D · C | L15-A: validar a comparação; L15-B: fornecer dados econômicos ou decidir pelo tratamento qualitativo; L15-C: fornecer as suposições de negócio | Validação e dados com fonte | Equipe | Três subitens encerrados | Documentação | P1 |
| L16 | A | — | Seção 14.7 | — | Concluído | Documentação | — |
| L17 | C | Decidir a versão definitiva do protótipo (A, B ou C, seção 14.7), inclusive a usada na demonstração da M3, e as demais divergências | Decisão registrada | Equipe | Divergências decididas | Documentação, Apresentação | P0 |
| L18 | A | — | `img/uml/` | — | Concluído | UML | — |
| L19 | C · B | Agentes: reunir a fundamentação das fontes sobre o escopo de atividades e estados (seção H). Equipe: decidir "criar" ou "não aplicável" | Decisão registrada com fundamentação | Fundamentação; equipe | Decisão registrada | UML | P1 |
| L20 | B · C | Agentes: revisão documental de cobertura do UC-G, 409 e idempotência no SQ-G e classes omitidas do CL-G (seção H). Equipe: leitura em projetor e decisão sobre correções no Figma | Relatório de revisão; decisão | Autorização para editar o Figma, se houver correção | Revisão registrada | UML, Apresentação | P1 |
| L21 | G | Só acompanhamento | — | Implementação futura | Fora do escopo | Banco | P2 |
| L22 | C · B | Agentes: proposta de destino do dicionário preliminar. Equipe: decidir sobre ele e sobre o PR #126 | Decisões registradas | Equipe | Decisões registradas | Banco | P1 |
| L23 | B | Agentes: revalidação sistemática das 79 FKs (SQL ↔ `.mwb` ↔ recortes DB/EER ↔ multiplicidades CL). Equipe: leitura em projetor | Relatório de revisão | — (projetor: equipe) | Revisão registrada | Banco, UML | P1 |
| L24 | C · B | Agentes: propor o vínculo caso → classe item a item e a classificação das 4 tabelas sem classe. Equipe: aprovar a matriz e decidir o PR #126 | Matriz aprovada | Proposta; equipe | Vínculos aprovados com fonte | Documentação, UML, Banco | P1 |
| L25 | C · F | Integrantes regularizam comentários, pareceres e checklists; atribuição das 5 issues sem assignee (#274–#278 na coleta de 28/11); consulta ao professor sobre a criação concentrada (seção G) | Registros no GitLab; esclarecimento | Equipe; professor | Tarefas regularizadas; criação esclarecida | Processos (5) | P0 |
| L26 | C · F | Fechar nativamente as tarefas depois da validação e fazer nova coleta somente leitura | Fechamentos definitivos | Validação (monitoria); L25 | Métricas oficiais recalculadas | Processos (5) | P1 |
| L27 | G | Atualizar os capítulos quando as pendências de origem fecharem | — | L06, L07, L15, L24, L25, L26 | Capítulos atualizados | Documentação | P2 |
| L28 | C | Encerrar junto com a L24 | Ver L24 | L24 | L24 encerrada | Documentação | P1 |
| L29 | C · D | Ensaio cronometrado, teste em projetor, aprendizados reais no slide 22 e aprovação da equipe | Registros do ensaio e da aprovação; relatos | Henrique; equipe; L17 | Ver registro B | Apresentação (15) | P0 |
| L30 | D | A equipe preenche a autoavaliação 360° coletiva da M3 | Avaliação preenchida | Equipe | Avaliação vinculada | Autoavaliação (5) | P0 |
| L31 | E | Encerrar junto com a L08 | Ver L08 | L08 | L08 encerrada | Cliente (5) | P0 |
| L32 | C · B | Decidir D6. Agentes: exportar nos formatos escolhidos (seção H) | Decisão; arquivos | Equipe; autorização de leitura do Figma | Arquivos no formato decidido | UML, Documentação | P1 |
| L33 | C | Decidir licença, titulares e ano, ou registrar que não haverá licença | Decisão registrada | Equipe | Decisão; `LICENSE` só depois | Documentação | P2 |
| L34 | G | Só acompanhamento | — | — | Fora do escopo | — | P2 |
| L35 | D | Cada integrante confirma o próprio nome completo para publicação | Confirmação dos integrantes | Equipe | Nomes confirmados | Documentação | P1 |

**Contagem:**

| Situação | Quantidade |
|---|---:|
| Resolvidas com evidência (A) | 4 |
| Abertas | 31 |

Categoria principal das 31 abertas:

| Cat. | Qtd. | IDs |
|---|---:|---|
| B | 2 | L20, L23 |
| C | 16 | L04, L06, L09, L10, L12, L13, L17, L19, L22, L24, L25, L26, L28, L29, L32, L33 |
| D | 4 | L05, L15, L30, L35 |
| E | 4 | L07, L08, L11, L31 |
| F | 2 | L02, L03 |
| G | 3 | L21, L27, L34 |

L19, L22, L24 e L32 também têm parte B, que os agentes podem preparar.

<a id="g-pauta-do-comitê-de-decisões-e-da-monitoria-3"></a>

## G. Pauta do comitê de decisões e da Monitoria 3

**Datas do cronograma arquivado (R68), sujeitas a confirmação (L02):** Monitoria 3 em 01/12/2026, entrega da M3 em 08/12/2026 e Avaliação da Fábrica em 15/12/2026. As correções apontadas na monitoria são obrigatórias para a apresentação (R67 §3). A recomendação técnica abaixo **não** é decisão: as decisões são da equipe.

### G.1 Decisões da equipe

| Tema (IDs) | Contexto | Alternativas | Recomendação técnica | Consequência de não resolver |
|---|---|---|---|---|
| Versão definitiva do protótipo (L17) | Coexistem três versões (seção 14.7). A demonstração da M3 usa a página `Fluxo Final — CORREÇÕES AUDITORIA` (PR #127/#137, não mesclados) | A: canônica (`5926:1014`), sem E06/E07/E16; B: página de correções; C: outra combinação registrada | Decidir antes do ensaio. B é a única com os fluxos de troca e administração já usados e verificados estruturalmente | Demonstração apoiada em versão não oficializada; L17 aberta |
| Decisões funcionais (L09, L12, L13) | Ressalvas Q01–Q09, 8 lacunas de casos de uso e permissões não explícitas | Decidir agora ou registrar como limitação conhecida da V1 | Registrar ao menos a posição da equipe (manter, alterar ou limitação conhecida) | Documentação com ressalvas abertas |
| Qualidade dos requisitos (L10, L11) | Prioridade e estabilidade não classificadas (D8); correção sem validação da cliente | Classificar (por exemplo, MoSCoW) ou registrar que não haverá classificação | Decisão expressa de Kauã (D8), registrada | Características de qualidade parcialmente atendidas |
| Formatos editáveis (L32, D6) | Hoje: Figma por link (protótipo e UML) e `.mwb`/SQL (banco) | Só links; exportar PDF/SVG das pranchas; arquivo `.fig` | Manter `.mwb`/SQL e acrescentar exportações das pranchas, se a disciplina pedir arquivo | Item "arquivos editáveis" parcial |
| Licença (L33, D10) | Não há `LICENSE`; o MIT do modelo DoaÍ não se aplica | Licença aberta (titulares e ano) ou nenhuma licença | Decisão expressa; nenhum arquivo é criado sem ela | Item de licenciamento não atendido |
| Identificação da equipe (L35) | O README usa os nomes de exibição do GitLab | Publicar nomes completos ou manter os de exibição | Cada integrante confirma o que deseja publicar | Identificação parcial |
| Contribuições individuais e regularização das issues (L25, L26) | Autoria concentrada na M2 e na M3; nenhum comentário de usuário; 0 fechamentos definitivos (seções 10.6 e 23.7) | Regularizar antes da monitoria ou esclarecer primeiro com o professor | Regularizar comentários e checklists das tarefas já feitas e levar o esclarecimento à monitoria; não alterar autoria | Risco no critério Processos (5) |
| Autoavaliação 360° (L30) | Exigida por milestone (R67 §9) | Preencher no meio exigido pelo AVA | Preencher antes da entrega | Critério Autoavaliação (5) sem evidência |
| Avaliação da cliente (L08, L31, L07, L11) | Nenhum registro localizado | Apresentar o registro existente ou realizar a avaliação | Verificar se já ocorreu; se não, agendar com a cliente | Critério Nota do Cliente (5) sem evidência |
| Aprendizados reais (L29) | O slide 22 tem espaço reservado | Cada integrante relata; Henrique apresenta em nome da equipe | Coletar antes do ensaio | Item obrigatório "aprendizagem" incompleto (R67 §8) |
| Ensaio e projetor (L29) | Duração planejada de 14:10, não ensaiada | Ensaio com a ferramenta privada e teste no equipamento da sala | Ensaiar pelo menos uma vez cronometrado e testar o link do protótipo | Risco de estourar 15 min ou falhar a demonstração |

### G.2 Questões para o professor ou o AVA

1. Confirmação do calendário (L02).
2. Criação concentrada das issues numa só conta na M2 e na M3, com movimentação distribuída: como deve ser regularizada (L25; R67 §4; RFP §7)?
3. Fechamento nativo: deve ocorrer na monitoria ou após ela? Como tratar o fechamento revertido da #34 (convenção operacional da equipe, seção 23.7)?
4. Divergência entre fontes: a oficina atribui pontos de métricas diferentes da rubrica da M3, que dá 5 a Processos (R67 §9.1 × R70).
5. Escopo esperado de diagramas de atividades e de estados (L19). Com base na fundamentação da Rodada 4N: bastam as máquinas das classes cujo estado governa regras (troca, tarefa, plantão), com justificativa para as demais?
8. A revisão cruzada (seção 7 do material) exige conferência tela → atributo para todas as 17 telas ou um recorte é aceito (R4N-08)?
9. Estados presentes no SQL, mas sem evento documentado (CANCELADA na troca, CONCLUIDO no plantão, ENCERRADA na rede), devem aparecer na máquina de estados com nota ou ser omitidos até a decisão?
6. Formato editável esperado para a entrega (L32).
7. Se há exigência de participação oral de todos os integrantes. Nenhuma foi localizada nas fontes consultadas; a equipe decidiu por apresentador único.

### G.3 Prioridades para a monitoria

1. **P0:** L29/L04 (validar a apresentação), L17 (versão do protótipo), L25 (regularização e esclarecimento), L30 (360°), L08/L31 (cliente), L02 (calendário).
2. **P1:** L26 (fechamentos após a validação), L35, L06/L07/L11, L09/L10/L12/L13, L15, L19, L20, L22, L23, L24/L28, L32.
3. **P2:** L03, L05, L27, L33, L21, L34.

<a id="h-delimitação-das-próximas-rodadas-técnicas"></a>

## H. Delimitação das próximas rodadas técnicas

Princípio: não transformar toda lacuna em nova obrigação. A UML da disciplina é tratada como modelagem seletiva, com base no resumo [`diretrizes-professor.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/diretrizes-professor.md), cuja fonte original ainda não foi validada (L05). Nenhuma das ações abaixo foi iniciada nesta rodada.

| ID | Os agentes podem fazer sem intervenção humana | Depende de pessoas | Saída esperada |
|---|---|---|---|
| L20 | Conferir a cobertura RF/US do UC-G contra os índices canônicos; verificar se 409 e idempotência aparecem no SQ-G; listar as classes omitidas do CL-G contra a especificação; consolidar o estado de AUD-M2-013 | Leitura em projetor; autorização para corrigir o Figma | Relatório de revisão com item por pendência declarada |
| L23 | Revalidar as 79 FKs entre SQL, `.mwb`, recortes DB/EER e multiplicidades dos CL-0x, registrando divergências | Leitura em projetor; parecer docente, se a equipe quiser | Relatório de cardinalidades |
| L05 | Nada além do já feito (fontes autorizadas consultadas sem resultado) | A equipe fornece o PDF e a transcrição ou valida o resumo | — |
| L19 | Reunir o que R67, R69 e o resumo da aula dizem sobre atividades e estados e propor redação "não aplicável" ou "a criar" | Decisão da equipe; esclarecimento do professor, se houver dúvida | Nota de fundamentação para decisão |
| L22 | Propor o destino do dicionário preliminar (atualizar ou marcar como histórico, com remissão ao físico) e resumir o PR #126 para decisão | Decisão da equipe | Proposta de decisão |
| L24 / L28 | Propor o vínculo caso → classe item a item a partir das especificações UC/CL e classificar as 4 tabelas sem classe (técnicas ou lacunas) | Aprovação da equipe | Matriz proposta para aprovação |
| L32 | Exportar por leitura do Figma, nos formatos que a equipe escolher, e versionar com SHA-256 | Decisão D6 | Arquivos exportados |


### H.1 Resultado da Rodada 4N (29/11/2026)

Relatório: [REVISAO_TECNICA_UML_E_BANCO_M3.md](REVISAO_TECNICA_UML_E_BANCO_M3.md). A revisão técnica foi concluída para L19, L20 e L23 e parcialmente para L05; **nenhuma pendência foi encerrada**, porque os critérios originais dependem de decisão da equipe, leitura em projetor ou validação. Separação:

| ID | Revisão técnica (agentes) | Teste em projetor | Aprovação da equipe | Validação docente |
|---|---|---|---|---|
| L05 | Parcial: orientações verificadas pelo ChatGPT confrontadas com o resumo | — | Validar o resumo ou disponibilizar o HTML | — |
| L19 | Concluída: inventário e recomendação | — | Decidir quais máquinas produzir e os eventos de R4N-02, R4N-03 e R4N-04 | Opcional (G.2) |
| L20 | Concluída: UC-G, CL-G, SQ-G, AT-G, AUD-M2-013 | Pendente | Decidir sobre R4N-05, R4N-06 e R4N-08 | Opcional |
| L23 | Concluída: 79 FKs, sem divergência | Pendente | Ciência | Opcional |

Achados R4N-01 a R4N-09: [seção 6 do relatório](REVISAO_TECNICA_UML_E_BANCO_M3.md#6-achados). Próximas rodadas executáveis pelos agentes, sem decisão prévia: R4N-08 (tela → atributo). As demais dependem de decisão ou autorização para editar o Figma.
