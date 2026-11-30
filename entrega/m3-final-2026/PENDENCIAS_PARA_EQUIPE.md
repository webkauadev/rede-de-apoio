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

**35 IDs rastreados:** 20 abertos e 15 resolvidos com evidência (L01, L14, L16 e L18; na Rodada 4P, L09, L10, L12, L19, L20, L22, L23, L24, L28 e L32 — ver [H.3](#h3-resultado-da-rodada-4p-29112026); na Rodada 4P.1, L13 — ver [H.4](#h4-resultado-da-rodada-4p1-30112026)). A L35 foi aberta na Rodada 4I. Na Rodada 4J, L22, L24, L28 e L35 avançaram, sem que nenhum critério de conclusão fosse integralmente satisfeito. Na Rodada 4K, a L18 foi resolvida e a L32 avançou. Na Rodada 4L, a L16 foi resolvida, e a L17 passou a incluir a escolha da versão definitiva do protótipo. Na Rodada 4M, L04, L25, L26 e L29 foram atualizadas com as evidências produzidas desde a 4L (apresentação consolidada e métricas do semestre), nenhuma pendência foi encerrada e todas receberam classificação operacional ([seção F](#f-classificação-operacional-rodada-4m)).

A existência de um ID não significa que a atividade não aconteceu: muitas pendências dependem apenas de a equipe **apresentar evidência** de algo que pode já existir fora do repositório.

Tipos usados: EQUIPE, CLIENTE, PROFESSOR/AVA, PESQUISA, REVISÃO TÉCNICA e ACOMPANHAMENTO. Não há responsáveis nem prazos atribuídos, porque as fontes não os registram.

| ID | Item pendente | O que precisa ser feito ou fornecido | Tipo | Evidência necessária | Onde inserir | Situação | Critério de conclusão |
|---|---|---|---|---|---|---|---|
| L01 | Critérios e pontuação oficiais da M3 | Conferir a rubrica oficial | PROFESSOR/AVA | Diretrizes GERAIS §9.1, cópia arquivada (R67) | README, "Objetivo da entrega M3"; [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md) | **RESOLVIDA COM EVIDÊNCIA** (Rodada 4H.1), com a ressalva de que a cópia arquivada pode não refletir alterações posteriores no AVA | Pontuação conferida e registrada com procedência |
| L02 | Datas de monitoria, entrega e avaliação | Confirmar o calendário definitivo | PROFESSOR/AVA | Cronograma (R68): 01/12/2026, 08/12/2026 e 15/12/2026, declarado "não definitivo" | README, "Situação acadêmica"; [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md) | ABERTA — datas conferidas na cópia arquivada; calendário definitivo pendente; pauta P-01 (Rodada 4O) | Calendário definitivo confirmado no AVA |
| L03 | Homologação acadêmica | Informar se já houve parecer ou nota do professor e apresentar o registro | PROFESSOR/AVA | Parecer, nota ou registro oficial | README, "Situação acadêmica"; [seção 17.1](projeto.md#171-como-ler-as-evidências-uml-capítulos-1720) | ABERTA — comprovação não localizada nas fontes consultadas; pauta P-02 (Rodada 4O) | Registro oficial vinculado |
| L04 | Material de apresentação anterior pertence à M2 | Ver L29: o roteiro e a primeira versão em HTML da M3 já existem | EQUIPE | Ver L29 | Ver L29 | ABERTA — **condição de fato superada** (Rodada 4M): já existe a apresentação consolidada da M3 (ver L29); pelo critério original, encerra junto com a L29 | Encerrada junto com a L29 |
| L05 | PDF e transcrição da aula de UML não versionados | Fornecer o PDF e a transcrição, ou validar o resumo `diretrizes-professor.md` | EQUIPE | Arquivos versionados ou validação registrada | [Capítulo 25](projeto.md#25-referências); [revisão técnica, seção 1](REVISAO_TECNICA_UML_E_BANCO_M3.md#1-fontes-e-orientação-acadêmica-l05) | ABERTA — **parcialmente atendida** (Rodada 4N): a fonte original, "UML — Modelagem do Sistema" (Unidade 4, IFRO 2026/2), foi recuperada pelo ChatGPT, que verificou as seções 1, 5.5, 6.2 e 7; continua indisponível no ambiente local dos agentes e não versionada; divergências com o resumo registradas; pauta P-10 (Rodada 4O) | Fonte disponível ou validação registrada |
| L06 | RFP da cliente | Decidir se uma cópia da RFP será versionada no repositório e confirmar a correspondência com o AVA vigente | EQUIPE | RFP localizada na cópia arquivada (R69) | [Capítulo 6](projeto.md#6-usuários-papéis-e-stakeholders); [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md) | ABERTA — RFP **localizada** e registrada; versionamento e confirmação pendentes; pauta D-18 e P-06 (Rodada 4O); Rodada 4P: D-18 registrada (referência à RFP arquivada, sem republicação); **parcial**: correspondência com o AVA vigente (P-06) | Decisão registrada e correspondência confirmada |
| L07 | Dados da cliente e demais stakeholders | Fornecer os dados autorizados da cliente e a lista de stakeholders. A RFP identifica apenas Giulia e o contexto dos cuidadores | CLIENTE | Informação validada com a cliente | [Capítulo 6](projeto.md#6-usuários-papéis-e-stakeholders) | ABERTA; pauta C-01 (Rodada 4O) | Dados inseridos com fonte; nada presumido |
| L08 | Avaliação da cliente | Informar se a avaliação já ocorreu e apresentar o registro, ou providenciar sua realização | CLIENTE | Registro da avaliação, com data e autoria | README, "Itens fora do `projeto.md`" e "Situação acadêmica" | ABERTA — evidência não localizada nas fontes consultadas; pauta C-02 (Rodada 4O) | Registro real vinculado |
| L09 | Ressalvas Q01, Q02, Q03, Q04, Q06, Q07, Q08 e Q09 | Decidir cada ressalva, mantendo ou alterando o texto aprovado | EQUIPE | Decisão registrada no GitHub | [Capítulo 11](projeto.md#11-requisitos-funcionais); `caracteristicas_requisitos.md`, seção 7 | **RESOLVIDA COM EVIDÊNCIA** (Rodada 4P): Q02 decidida por D-08 (RC-07); Q01, Q03, Q04, Q06, Q07, Q08 e Q09 com interpretação registrada por D-10 ([`caracteristicas_requisitos.md` §7.3](caracteristicas_requisitos.md#73-interpretações-registradas-decisão-d-10-rodada-4p)) | Decisão registrada para cada ressalva |
| L10 | Prioridade e estabilidade dos requisitos (D8) | Decidir se haverá classificação e qual critério usar | EQUIPE | Decisão expressa de Kauã registrada no GitHub | [Capítulo 11](projeto.md#11-requisitos-funcionais); `caracteristicas_requisitos.md`, seção 8 | **RESOLVIDA COM EVIDÊNCIA** (Rodada 4P): decisão expressa de Kauã (D-12), registrada no PR #140; classificação técnica preliminar em [`caracteristicas_requisitos.md` §8.1](caracteristicas_requisitos.md#81-classificação-técnica-preliminar-decisão-d-12-rodada-4p). A validação das classificações segue na L11 | Decisão registrada; classificação só depois dela |
| L11 | Correção dos requisitos (aderência à necessidade da cliente) | Validar o conjunto RF/RNF com a cliente | CLIENTE | Registro da validação, com data | [Capítulo 11](projeto.md#11-requisitos-funcionais) | ABERTA; pauta C-03 (Rodada 4O); Rodada 4P: classificação preliminar de prioridade e estabilidade pronta para validação com a cliente | Validação registrada |
| L12 | Lacunas do inventário e pendências dos casos de uso | Decidir cada lacuna da seção 21.5 e as pendências por caso | EQUIPE | Decisões registradas | [Seção 21.5](projeto.md#215-lacunas-a-esclarecer-antes-da-especificação-completa) | **RESOLVIDA COM EVIDÊNCIA** (Rodada 4P): lacunas 1–7 decididas por D-11 ([seção 21.5](projeto.md#215-lacunas-a-esclarecer-antes-da-especificação-completa)) | Lacunas decididas; mudanças de fonte por PR próprio |
| L13 | Permissões de operações não explícitas na matriz | Definir quem pode operar plantões, tarefas, compromissos, medicamentos, consultas e T16 | EQUIPE | Regra registrada no GitHub | [Seção 21.7](projeto.md#217-especificação-formal--domínio-b-organização-dos-cuidados) | **RESOLVIDA COM EVIDÊNCIA** (Rodada 4P.1): matriz por operação O-01 a O-29 registrada e referenciada nos casos (§21.7), sem operação sensível pendente; DC-02 e DC-03 decididas pelo usuário. A integração à matriz canônica segue por PR próprio | Regra de permissão registrada |
| L14 | Critérios não declarados na U-02 e na U-08 | Declarar `US-036 CA2` (U-02) e `US-007 CA1` (U-08) no campo "Critérios utilizados" | REVISÃO TÉCNICA | Alteração da seção 21.6 na Rodada 4F.2 (PR #140) | [Seção 21.6](projeto.md#216-especificação-formal--domínio-a-pessoas-identidade-e-rede) | **RESOLVIDA COM EVIDÊNCIA** | Os dois campos declaram todos os critérios citados (verificação automática) |
| L15 | Sistemas similares, viabilidade e suposições de negócio. Subitens: **L15-A** sistemas similares; **L15-B** estudo de viabilidade; **L15-C** suposições de negócio | **L15-A:** validar a comparação com os três sistemas. **L15-B:** fornecer dados econômicos reais ou decidir pelo tratamento qualitativo; revisão de segurança e LGPD; validar o estudo. **L15-C:** fornecer as suposições de negócio e de operação | PESQUISA | Fontes oficiais legíveis; dados econômicos com fonte; decisões e validação da equipe | [Capítulos 7](projeto.md#7-abrangência-e-sistemas-similares), [8](projeto.md#8-suposições-e-dependências) e [9](projeto.md#9-estudo-de-viabilidade) | ABERTA — **L15-A parcial** (3 de 3 sistemas comparados com fonte oficial; aguarda validação da equipe); **L15-B parcial** (técnica, operacional e legal documentadas; econômica sem dados); **L15-C aberta**; pauta D-19 (Rodada 4O); Rodada 4P: D-19 registrada (análise qualitativa, sem dados inventados); **parcial**: validação da comparação (L15-A) e suposições da equipe (L15-C) | Os três subitens encerrados com fontes e validação; a L15 só é resolvida quando todos estiverem resolvidos |
| L16 | Conferência do Figma atual | Conferir o snapshot de 09/10/2026 contra o Figma atual, inclusive após o PR #127 | REVISÃO TÉCNICA | Registro da conferência ou nova exportação datada | [Seção 14.7](projeto.md#147-conferência-do-protótipo-com-o-figma-atual-rodada-4l) | **RESOLVIDA COM EVIDÊNCIA** (Rodada 4L): 26 frames conferidos pixel a pixel; 15 versões atuais exportadas | Conferência registrada |
| L17 | Divergências do protótipo | Decidir a versão definitiva do protótipo (A, B ou C, seção 14.7), N03, telas de US-012/US-013, `SCREEN_STATES.md`, transições e "TARGET" | REVISÃO TÉCNICA | Decisões registradas | [Seção 15.6](projeto.md#156-limitações-e-divergências) | ABERTA; pauta D-13; o destino de N03 já está definido pela regra canônica; achados R4O-03, 04, 08 e 09 (Rodada 4O); Rodada 4P: versão B como candidata (D-13) e correções R4O-01 a R4O-10 no protótipo candidato (`projeto.md` §15.7); **parcial**: oficialização depende de revisão e teste; Rodada 4P.1: regressões recuperadas (984/984 arestas da versão B preservadas, N01 no aceite restaurada, E07-409 e E16-H/Co/V/N reconstruídos; `projeto.md` §15.7.1); **parcial**: oficialização depende do teste humano; Rodada 4P.2: jornada da Pessoa Idosa incorporada (sem rotas de escrita) e referência única por jornada (`projeto.md` §15.7.2) | Divergências decididas |
| L18 | Capturas UML históricas | Gerar capturas ou exportações do estado atual dos diagramas | REVISÃO TÉCNICA | Imagens datadas do estado atual | [Seção 17.1](projeto.md#171-como-ler-as-evidências-uml-capítulos-1720); [MANIFESTO_ENTREGA_ACADEMICA.md](MANIFESTO_ENTREGA_ACADEMICA.md) | **RESOLVIDA COM EVIDÊNCIA** (Rodada 4K): 6 pranchas gerais e 19 diagramas da M2 exportados do Figma em 28/11/2026, em `img/uml/` | Evidência atual vinculada |
| L19 | Máquina de estados (D2) | Decidir se será criada ou registrada como não aplicável | EQUIPE | Decisão registrada, confrontada com o AVA | [Seção 17.3](projeto.md#173-outros-diagramas-de-atividades-e-máquinas-de-estados); [revisão técnica, seção 4](REVISAO_TECNICA_UML_E_BANCO_M3.md#4-máquinas-de-estados-l19) | **RESOLVIDA COM EVIDÊNCIA** (Rodada 4P): decisão D-01 registrada; MT-01 a MT-04 produzidas no Figma de trabalho e exportadas em PNG/SVG ([seção 17.3](projeto.md#173-outros-diagramas-de-atividades-e-máquinas-de-estados)) | Decisão registrada |
| L20 | Pendências declaradas pelas fontes UML | Revisar projetor, cobertura do UC-G, 409/idempotência, classes omitidas e AUD-M2-013 | REVISÃO TÉCNICA | Revisão registrada | [Seção 17.1](projeto.md#171-como-ler-as-evidências-uml-capítulos-1720); [revisão técnica, seção 3](REVISAO_TECNICA_UML_E_BANCO_M3.md#3-revisão-uml-l20) | **RESOLVIDA COM EVIDÊNCIA** (Rodada 4P): revisão registrada (4N, 4O, 4P) e SQ-IDEM produzido; a leitura em projetor passou à L29 | Revisão registrada |
| L21 | Integridade estrutural não comprova comportamento | Registrar apenas; exige testes de aplicação, fora do escopo documental | ACOMPANHAMENTO | — | [Seção 16.1](projeto.md#161-modelo-físico) | ABERTA (acompanhamento) | Fora do escopo desta entrega |
| L22 | Dicionário de dados e PR #126 | Decidir se o dicionário preliminar será atualizado ou aposentado; decidir sobre o PR #126 | EQUIPE | Decisões registradas | [Seção 16.5](projeto.md#165-limitações-e-pendências); [DICIONARIO_DE_DADOS_V1.md](DICIONARIO_DE_DADOS_V1.md) | **RESOLVIDA COM EVIDÊNCIA** (Rodada 4P): D-14 — dicionário preliminar histórico, `DICIONARIO_DE_DADOS_V1.md` como referência física, PR #126 como fonte analítica sem merge | Decisões registradas |
| L23 | Revalidação das cardinalidades e projetor | Revisar as cardinalidades e a leitura dos diagramas | REVISÃO TÉCNICA | Revisão independente ou parecer docente | [Seção 16.5](projeto.md#165-limitações-e-pendências); [revisão técnica, seção 5](REVISAO_TECNICA_UML_E_BANCO_M3.md#5-revalidação-das-79-chaves-estrangeiras-l23) | **RESOLVIDA COM EVIDÊNCIA** (Rodada 4P): revisão das 79 FKs registrada (4N) e auditada pelo ChatGPT; estrutura física inalterada; a leitura em projetor passou à L29 | Revisão registrada |
| L24 | Rastreabilidade classe, tabela e componente | Aprovar os vínculos consolidados; decidir o vínculo caso → classe item a item, o PR #126 e as 4 tabelas sem classe | EQUIPE | Matriz aprovada com fontes | [Seção 22.9](projeto.md#229-cobertura-e-lacunas-ponta-a-ponta); [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md) | **RESOLVIDA COM EVIDÊNCIA** (Rodada 4P): estrutura por grupo aprovada pelo usuário (D-15), com fonte explícita por vínculo e justificativa individual das 4 tabelas sem classe; não homologa cada vínculo | Vínculos aprovados com fonte explícita |
| L25 | Regularização acadêmica das 24 issues no GitLab | **Coleta concluída** (M3-GITLAB-01, 28/11/2026; ver [RASTREABILIDADE_GITLAB_M3.md](RASTREABILIDADE_GITLAB_M3.md)). **Regularização pendente:** cada integrante publica comentários com links das entregas, obtém o parecer do revisor e completa os checklists; Kauã atribui e movimenta as #274–#278; a equipe pede ao professor esclarecimento sobre a criação concentrada pela conta de Kauã (decisão operacional do Manual V2 × RFP §7). Não alterar autoria nem inventar movimentações | EQUIPE / PROFESSOR/AVA | Comentários, pareceres e checklists no GitLab; esclarecimento do professor | [Capítulo 10](projeto.md#10-metodologia-kanban); [RASTREABILIDADE_GITLAB_M3.md](RASTREABILIDADE_GITLAB_M3.md) | ABERTA — **coleta de evidências concluída**; regularização acadêmica pendente. Rodada 4M: visão do semestre na seção 10.6 (autoria distribuída na M1 e concentrada numa conta na M2 e na M3; nenhum comentário de usuário nas 190 issues) | Tarefas regularizadas e validadas; criação concentrada esclarecida |
| L26 | Métricas oficiais que dependem de fechamento nativo | **Disponíveis (coleta consolidada de 29/11/2026, capítulo 23, seções 23.6–23.10):** 190 issues, 186 com label `Closed`, 0 fechadas; 1 fechamento revertido (#34); Throughput por fechamentos definitivos = 0 (convenção operacional da equipe, não determinada pelo professor); indicadores auxiliares com denominadores (Lead Time 186; Cycle Time 138 de 186); WIP máximo 5, médio 0,90, atual 1. **Aguardam fechamento definitivo:** Lead Time e Cycle Time oficiais | EQUIPE / PROFESSOR/AVA | Fechamentos nativos definitivos das tarefas validadas | [Capítulo 23](projeto.md#23-processos-e-métricas) | ABERTA — **métricas do semestre calculadas**; Lead Time e Cycle Time oficiais aguardam fechamento definitivo | Métricas oficiais recalculadas com fonte e data |
| L27 | Capítulos pendentes ou parciais | Encerrar as pendências de origem (L06, L07, L15, L24, L25, L26 e as do capítulo 25) | ACOMPANHAMENTO | Ver as pendências de origem | [README](README.md#índice-e-situação-das-seções) | ABERTA; Rodada 4P: capítulos 11, 15, 16, 17, 18, 21, 22 e 24 atualizados; segue dependente de L06, L07, L15, L25 e L26 | Capítulos atualizados com fontes |
| L28 | Matrizes de rastreabilidade parciais | Ver L24 | ACOMPANHAMENTO | Ver L24 | [Capítulo 22](projeto.md#22-matrizes-de-rastreabilidade) | **RESOLVIDA COM EVIDÊNCIA** (Rodada 4P): encerrada junto com a L24 | Encerrada junto com a L24 |
| L29 | Apresentação final da M3 | Validar a apresentação consolidada: ensaio cronometrado, teste em projetor, aprendizados reais da equipe no slide 22, decisão da versão do protótipo usada na demonstração (L17) e aprovação da equipe. Formato exigido: modelagem do banco de dados, 10 a 15 minutos, com descrição do produto, equipe, métricas, dificuldades e aprendizagem (R67 §8 e §8.3) | EQUIPE | Registro do ensaio (tempo), do teste em projetor e da aprovação; aprendizados fornecidos pelos integrantes | README, "Itens fora do `projeto.md`"; [slides e notas](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/01-apresentacoes/m3-final-consolidada/TEXTOS_E_NOTAS.md) | ABERTA — **apresentação consolidada construída** (Rodada 4M): Figma [`Zd6KzeEU816Hubpjvr9nX3`, página `13:2`](https://www.figma.com/design/Zd6KzeEU816Hubpjvr9nX3/?node-id=13-2), 23 slides e 15 de reserva, 14:10 planejados, apresentador único Henrique Bonatto, [roteiro integral](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/05-roteiros/ROTEIRO_HENRIQUE_M3_FINAL.md), métricas do semestre e demonstração com plano B. Ferramenta privada de ensaio aprovada pelo ChatGPT para computador (não publicada, porque contém fotos). Limitações: sem ensaio, sem teste em projetor, navegação do protótipo conferida só estruturalmente, aprendizados ausentes, responsividade limitada em celulares, sem homologação. O roteiro e o HTML de 12 slides desta pasta são históricos; Rodada 4P: passa a incluir a leitura em projetor das pranchas e recortes antes vinculada a L20 e L23 | Ensaio dentro de 10–15 min, teste em projetor, aprendizados incorporados e aprovação da equipe registrados |
| L30 | Autoavaliação/avaliação 360° coletiva | A equipe preenche a autoavaliação/avaliação 360° **coletiva** da M3, refletindo aprendizagem, dificuldades e participação de cada membro (R67 §9) | EQUIPE | Avaliação 360° coletiva preenchida | README, "Itens fora do `projeto.md`" | ABERTA — não localizada nas fontes consultadas | Avaliação 360° coletiva vinculada |
| L31 | Avaliação da cliente (entregável) | Ver L08 | CLIENTE | Ver L08 | Ver L08 | ABERTA | Encerrada junto com a L08 |
| L32 | Materiais editáveis e imagens | Decidir o formato editável de entrega (D6) | EQUIPE | Decisão registrada | README, "Itens fora do `projeto.md`"; [MANIFESTO_ENTREGA_ACADEMICA.md](MANIFESTO_ENTREGA_ACADEMICA.md) | **RESOLVIDA COM EVIDÊNCIA** (Rodada 4P): formato decidido (D-16); SQL, `.mwb`, PNG, links do Figma e SVG das pranchas da 4P versionados com SHA-256; a confirmação docente segue em P-05 | Arquivos versionados no formato decidido |
| L33 | Licença do projeto (D10) | Decidir a licença, os titulares e o ano, ou registrar que não haverá licença aberta | EQUIPE | Decisão registrada | README, "Itens fora do `projeto.md`" | ABERTA; pauta D-17 (Rodada 4O); Rodada 4P: D-17 — nenhuma licença aberta criada; decisão coletiva sobre licenciamento pendente | Decisão registrada; `LICENSE` só depois dela |
| L34 | Issue #135 (vulnerabilidades na CI) | Acompanhar; fora do escopo documental | ACOMPANHAMENTO | — | — | ABERTA (acompanhamento) | Fora do escopo desta entrega |
| L35 | Identificação completa da equipe | Cada integrante confirma o próprio nome completo; os nomes de exibição do GitLab já estão no README | EQUIPE | Confirmação dos próprios integrantes | [README](README.md#equipe); [projeto.md](projeto.md) (cabeçalho) | ABERTA — nomes de exibição do GitLab registrados (Rodada 4J); confirmação pendente | Nomes completos confirmados |

## C. Lista prática para a equipe

A ordem segue o impacto nos entregáveis obrigatórios, conforme a pontuação conferida nas Diretrizes GERAIS (R67, [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md)), sem inventar critérios.

### P0 — Bloqueadores de entregáveis obrigatórios

1. **L02 — Calendário:** confirmar o calendário definitivo (a cópia arquivada o declara não definitivo). A L01 foi resolvida.
2. **L08 / L31 — Avaliação da cliente:** registro, se já ocorreu, ou sua realização.
3. **L29 / L04 — Apresentação final da M3:** apresentação consolidada construída (23 slides, 14:10 planejados, roteiro integral); faltam ensaio, teste em projetor (inclusive a leitura das pranchas e recortes, antes vinculada a L20 e L23), aprendizados reais e aprovação da equipe.
4. **L30 — Autoavaliação:** avaliação 360° coletiva da M3.
5. **L06, L07 — Cliente e RFP:** a RFP fica só como referência à cópia arquivada (D-18); faltam a correspondência com o AVA vigente (P-06) e os dados autorizados da cliente e dos stakeholders.
6. **L25 — GitLab:** coleta concluída; falta a regularização acadêmica das tarefas (comentários, pareceres, checklists, #274–#278) e o esclarecimento do professor sobre a criação concentrada.

### P1 — Insumos e decisões necessários

1. **L17 — Protótipo:** executar o checklist de teste humano do protótipo candidato (`projeto.md` §15.7.1, página `8098:3326`) antes de oficializá-lo.
2. **Aprovação coletiva das regras candidatas:** RC-01 a RC-07, CC-01 a CC-03, DC-01 a DC-03 e a matriz O-01 a O-29 já estão integradas como candidatas na branch do PR #140 (Rodada 4P.2), e a V1.1 (MIG-01) está sincronizada com SQL, Workbench e diagramas (Rodada 4P.3). Falta a equipe revisar e decidir o merge, inclusive a adoção da V1.1 no lugar da V1.
3. **L11 — Requisitos:** validar o conjunto e a classificação preliminar com a cliente.
4. **L15 — Capítulos 7, 8 e 9:** validar a comparação (L15-A) e fornecer as suposições de negócio (L15-C); a análise qualitativa foi adotada (D-19).
5. **L26 — GitLab:** Lead Time e Cycle Time oficiais aguardam fechamentos nativos.
6. **L27 — Capítulos pendentes:** consequência das pendências acima.

### P2 — Complementos e acompanhamento

1. **L05 — Referências:** material de aula e padrão bibliográfico.
2. **L03 — Homologação acadêmica:** acompanhar e vincular o registro oficial, quando existir.
3. **L33 — Licença:** decisão coletiva (D-17 mantém sem licença aberta).
4. **L35 — Identificação completa da equipe.**
5. **L21, L34 — Fora do escopo documental:** testes de aplicação e issue #135.

## D. Checklist de fechamento

Os checkboxes começam desmarcados e só são marcados com comprovação real. "Validação" inclui a auditoria do ChatGPT.

| ID | Informação recebida | Fonte verificada | Documento atualizado | Evidência vinculada | Validação necessária realizada | ChatGPT informado para auditoria |
|---|---|---|---|---|---|---|
| L01 | [x] (cópia arquivada do AVA) | [x] | [x] | [x] (R67, `FONTES_ACADEMICAS_AVA_M3.md`) | [ ] (aguarda auditoria) | [ ] |
| L02 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L03 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L04 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L05 | [x] (orientações verificadas pelo ChatGPT) | [ ] (original fora do ambiente local) | [x] (revisão técnica, seção 1) | [ ] | [ ] | [x] (Rodada 4N auditada) |
| L06 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L07 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L08 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L09 | [x] | [x] | [x] | [x] | [x] (autorização do usuário, Rodada 4P) | [ ] |
| L10 | [x] | [x] | [x] | [x] | [x] (autorização do usuário, Rodada 4P) | [ ] |
| L11 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L12 | [x] | [x] | [x] | [x] | [x] (autorização do usuário, Rodada 4P) | [ ] |
| L13 | [x] | [x] | [x] | [x] | [x] (autorização do usuário, Rodada 4P.1) | [ ] |
| L14 | — (correção interna) | [x] | [x] | [x] (seção 21.6, Rodada 4F.2) | [ ] (aguarda auditoria) | [ ] |
| L15 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L16 | [x] (exportação de leitura do Figma, 28/11/2026) | [x] | [x] (seção 14.7) | [x] (`img/prototipo/atual-2026-11-28/`) | [ ] (aguarda auditoria) | [ ] |
| L17 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L18 | [x] (exportação de leitura do Figma, 28/11/2026) | [x] | [x] (seção 17.1; manifesto) | [x] (`img/uml/`) | [ ] (aguarda auditoria) | [ ] |
| L19 | [x] (CHECKs do SQL, CL-0x, decisões DB) | [x] | [x] (revisão técnica, seção 4) | [x] | [x] (autorização do usuário, Rodada 4P) | [x] (Rodada 4N auditada) |
| L20 | [x] (Figma lido em 29/11; especificações) | [x] | [x] (revisão técnica, seção 3) | [x] | [x] (revisões 4N/4O auditadas; SQ-IDEM na 4P) | [x] (Rodada 4N auditada) |
| L21 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L22 | [x] (SQL e extração do MySQL) | [x] | [x] (DICIONARIO_DE_DADOS_V1.md; seção 16.5) | [x] | [x] (autorização do usuário, Rodada 4P) | [ ] |
| L23 | [x] (SQL, `.mwb`, recortes DB, slides, CL) | [x] | [x] (revisão técnica, seção 5) | [x] | [x] (revisão 4N auditada) | [x] (Rodada 4N auditada) |
| L24 | [x] (especificação UML, PR #126, COMPONENT_MAP) | [x] | [x] (MATRIZ_RASTREABILIDADE_TECNICA.md; seção 22.10) | [x] | [x] (autorização do usuário, Rodada 4P) | [ ] |
| L25 | [x] (coleta GET, 28/11/2026) | [x] | [x] (capítulo 10; RASTREABILIDADE_GITLAB_M3.md) | [x] (links das issues) | [ ] (regularização pela equipe) | [ ] |
| L26 | [x] (coleta GET, 28/11/2026) | [x] | [x] (capítulo 23) | [x] (eventos de label e de estado) | [ ] (aguarda fechamentos nativos) | [ ] |
| L27 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L28 | [x] | [x] | [x] | [x] | [x] (autorização do usuário, Rodada 4P) | [ ] |
| L29 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L30 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L31 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L32 | [x] | [x] | [x] | [x] | [x] (autorização do usuário, Rodada 4P) | [ ] |
| L33 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L34 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| L35 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

## E. Pendências por natureza

Cada ID aparece uma vez, pela natureza principal da providência. A classificação não altera as situações do registro B.

**Preparar a entrega não depende de todas as pendências.** O material pode ser montado e apresentado com os placeholders atuais. Homologação ou nota do professor (L03) não é pré-condição para preparar o que será apresentado a ele.

| Natureza | IDs | Qtd. | Providência |
|---|---|---:|---|
| Conteúdo documental produzido (resolvidas com evidência) | L01, L09, L10, L12, L13, L14, L16, L18, L19, L20, L22, L23, L24, L28, L32 | 15 | — |
| Revisões técnicas restantes | L27 | 1 | Atualizar capítulos conforme as demais pendências fecharem |
| Decisões da equipe | L05, L06, L15, L17, L25, L26, L30, L33, L35 | 9 | Decidir, fornecer material e registrar; L17 com a parte técnica concluída (falta o teste humano) |
| Informações da cliente | L07, L08, L11, L31 | 4 | Dados autorizados, avaliação e validação dos requisitos e da classificação preliminar |
| Decisões do professor | L02, L03 | 2 | Calendário definitivo e registro oficial; a L25 também depende de esclarecimento do professor |
| Validação da apresentação | L29, L04 | 2 | Ensaio, projetor (inclusive leitura das pranchas), aprendizados e aprovação |
| Fora do escopo da FS I | L21, L34 | 2 | Testes de aplicação e vulnerabilidades da CI; só acompanhamento |
| **Total** | | **35** | |

<a id="f-classificação-operacional-rodada-4m"></a>

## F. Classificação operacional (Rodada 4M)

> **Registro histórico:** a classificação abaixo retrata a Rodada 4M (31 abertas). A situação atual está nos registros B e E e na seção [H.3](#h3-resultado-da-rodada-4p-29112026).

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

> **Situação (Rodada 4P, 29/11/2026):** as recomendações D-01 a D-19 foram **autorizadas pelo usuário**, sem ressalvas, e estão registradas em [DECISOES_E_REGRAS_CANDIDATAS_M3.md](DECISOES_E_REGRAS_CANDIDATAS_M3.md). Isso não é aprovação coletiva da equipe, homologação docente nem validação da cliente. As decisões complementares DC-01 a DC-03 foram autorizadas pelo usuário na Rodada 4P.1. Segue pendente a integração coletiva das regras candidatas às fontes canônicas.

Pauta reorganizada na Rodada 4O em perguntas numeradas e respondíveis. Cada uma traz contexto, alternativas, recomendação técnica (**não** é decisão), consequência e artefatos afetados. A equipe responde citando o ID (ex.: "D-03: a"). Mudanças em requisito, regra, SQL, Figma ou protótipo seguem por PR próprio e revisão humana. Fundamentação técnica: [REVISAO_TECNICA_UML_E_BANCO_M3.md](REVISAO_TECNICA_UML_E_BANCO_M3.md).

Assuntos já resolvidos pelas fontes **não** entram na pauta:
- natureza da troca (DB-006, Q02-N);
- destinatário de N02 (DB-030, Q05);
- conclusão única da tarefa sem reabertura (DB-007);
- uma rede histórica por pessoa idosa (DB-001);
- critérios de aceite (P01/#73).

#### Grupo A — Ciclo de vida e modelagem UML (L19, L20)

**D-01 — Quais máquinas de estados a equipe produz para a M3?** (L19)
- *Contexto:* seis classes têm atributo de status, situação ou estado. As especificações preliminares estão prontas (revisão técnica, seção 10).
- *Alternativas:*
  - (a) troca, tarefa e anexo agora; plantão depois de D-03;
  - (b) só troca e tarefa;
  - (c) nenhuma, registrando "não aplicável".
- *Recomendação:* **(a)**. A alternativa (c) contraria a regra da aula (seção 6.2 do material).
- *Consequência:* (a) ou (b) atendem à pergunta 4 da revisão cruzada; (c) deixa o critério UML exposto na monitoria.
- *Artefatos:* Figma (nova prancha, após autorização); `projeto.md` 17.3; revisão técnica, seção 10.

**D-02 — Como sai do estado PENDENTE uma troca que não foi respondida?** (L19; R4O-10)
- *Contexto:* aceite e recusa exigem versão válida (SQ-02). Se o plantão muda, a troca fica PENDENTE para sempre. O SQL já prevê CANCELADA, mas sem evento.
- *Alternativas:*
  - (a) o solicitante cancela enquanto a troca está pendente, sem guarda de versão (proposta do ChatGPT);
  - (b) o sistema cancela ou invalida a troca quando o plantão é alterado, reatribuído ou cancelado;
  - (c) (a) + (b);
  - (d) nada na V1, registrando como limitação conhecida.
- *Recomendação:* **(b) como mínimo**, porque é a única que elimina o estado sem saída. (c) se a equipe também quiser a ação manual.
- *Consequência:* (a), (b) e (c) exigem novo critério na US-012 ou na US-013 (aprovação no GitHub) e definição de autoria e instante do cancelamento. (a) exige um delta na tela E06-P. (d) mantém a lacuna na máquina de estados.
- *Artefatos:* US-012/US-013 (critério); SQ-02 (nota); SQL (semântica de `respondido_por` ou novas colunas, em PR próprio); E06-P; MT-01.

**D-03 — Como o plantão chega a CONCLUIDO?** (L19; R4O-11)
- *Contexto:* CONCLUIDO existe no SQL sem evento; `historico_plantao` não tem esse tipo de evento; a T04 já mostra "Encerrado" pelo horário.
- *Alternativas:*
  - (a) condição **derivada** do horário, sem transição persistida; CONCLUIDO fica reservado;
  - (b) transição persistida por rotina temporal (proposta do ChatGPT), com mudança no histórico do SQL;
  - (c) conclusão explícita por um usuário (funcionalidade nova).
- *Recomendação:* **(a)**. É coerente com US-011 CA3 e DB-011 e não exige mudança estrutural.
- *Consequência:* (a) MT-03 = AGENDADO → CANCELADO, com nota. (b) exige rotina agendada e PR no SQL. (c) exige RF/US novos.
- *Artefatos:* MT-03; SQL (só em b); capítulo 16 (nota).

**D-04 — O encerramento da rede entra na V1?** (L19)
- *Contexto:* nenhum RF ou US trata do encerramento. Com DB-001 (A1), encerrar seria definitivo para a pessoa idosa. Leitura pós-encerramento, CSV e acesso da Pessoa Idosa estão indefinidos.
- *Alternativas:*
  - (a) ENCERRADA como estado reservado, fora da V1;
  - (b) definir a regra (quem encerra, leitura posterior, reativação) com RF/US novos.
- *Recomendação:* **(a)**.
- *Consequência:* (a) não há máquina de rede; justificativa no capítulo 17. (b) envolve requisito, permissões, SQL (`encerrada_em`) e telas.
- *Artefatos:* `projeto.md` 17.3; requisitos (só em b).

**D-05 — O cancelamento de tarefa precisa de US própria?** (R4O-12)
- *Contexto:* CANCELADA tem origem só em DB-028 (desligamento de membro); RF21 não prevê cancelar.
- *Alternativas:*
  - (a) manter só a via de DB-028, com nota na máquina;
  - (b) critério ou US de cancelamento de tarefa.
- *Recomendação:* **(a)**.
- *Consequência:* (b) amplia o escopo da V1.
- *Artefatos:* MT-02; RF21/US-024 (só em b).

**D-06 — A equipe produz o diagrama de sequência do replay idempotente?** (L20; R4N-06)
- *Contexto:* a especificação preliminar (revisão técnica, seção 12) é suficiente sem inventar contrato.
- *Alternativas:*
  - (a) produzir o SQ-IDEM;
  - (b) registrar justificativa no capítulo 18 (o material não exige um diagrama por cenário).
- *Recomendação:* **(a)**, porque a ordem das mensagens não é óbvia (seção 5.5 do material).
- *Consequência:* (b) deixa o cenário só em texto.
- *Artefatos:* Figma; `projeto.md` 18.

#### Grupo B — Requisitos, permissões e dados de tela (L09, L10, L12, L13)

**D-07 — Quem pode operar plantões, tarefas, compromissos, medicamentos, consultas e preferências (T16)?** (L13)
- *Contexto:* a matriz de permissões não atribui essas operações. Os casos U-12–U-30 usam "usuário autorizado".
- *Alternativas:*
  - (a) adotar a regra proposta abaixo;
  - (b) registrar como limitação da V1.

  Regra proposta em (a), a partir das colunas já existentes na matriz:
  - Familiar Principal administra plantões e tarefas;
  - Apoio e Emergência executam ou registram quando são Plantonista Atual ou têm responsabilidade atribuída;
  - Profissional da Saúde atua em medicamentos e consultas no seu domínio autorizado;
  - T16 vale para cada usuário sobre as próprias preferências;
  - Pessoa Idosa só lê.
- *Recomendação:* **(a)**, registrada no GitHub.
- *Consequência:* (a) fecha as guardas de autorização das máquinas (L13 nas seções 10.1–10.3). (b) mantém "usuário autorizado" genérico.
- *Artefatos:* matriz de permissões (PR próprio); `projeto.md` 21.7–21.9.

**D-08 — Quem pode solicitar uma troca e quem pode ser destinatário?** (L09, Q02)
- *Alternativas:*
  - (a) solicita o responsável atual do plantão; destinatário é membro com vínculo ativo, Familiar ou Profissional;
  - (b) qualquer membro vinculado solicita.
- *Recomendação:* **(a)**. A US-012 fala em "responsabilidade atribuída", e o E06 mostra o responsável atual como solicitante.
- *Consequência:* define a guarda de TR-1.
- *Artefatos:* RF09/US-012 (nota ou critério); MT-01.

**D-09 — Como tratar as divergências entre telas e atributos?** (R4O-01, 02, 05, 06, 07)
- *Alternativas por item:*
  - (a) ajustar o protótipo ao modelo;
  - (b) ajustar o modelo (CL/SQL) ao protótipo;
  - (c) registrar como limitação do protótipo.
- *Recomendação:*
  - R4O-01 (categorias do diário): (a), usando os três tipos do domínio;
  - R4O-02 (observação do medicamento): (c);
  - R4O-05 (responsável obrigatório): (a);
  - R4O-06 (consulta × recomendação): (a);
  - R4O-07 (ficha de emergência): (c).
- *Consequência:* (b) mexe no SQL e no CL; (a) mexe no Figma (L17).
- *Artefatos:* Figma (T06, T07, T08, T09, T10, T15); CL-03; SQL (só em b).

**D-10 — Qual a posição da equipe sobre as ressalvas Q01, Q03, Q04, Q06, Q07, Q08 e Q09?** (L09)
- *Alternativas:* (a) manter o texto aprovado e registrar a interpretação; (b) alterar o texto por PR.
- *Recomendação:* **(a)** para todas, com estas interpretações:
  - Q01: referência à decisão sobre convites (DB-017);
  - Q03: "relevante" conforme as regras de auditoria;
  - Q04: executor opcional, já anulável no SQL;
  - Q06: "rapidamente" como diretriz de design;
  - Q07: elegíveis segundo as regras de notificação;
  - Q08: T17 só para o Familiar Principal (US-033);
  - Q09: `screens` lista as superfícies, não os destinos.
- *Consequência:* encerra a L09 sem mudar requisito.
- *Artefatos:* `caracteristicas_requisitos.md`, seção 7; capítulo 11.

**D-11 — O que fazer com as lacunas 1–3 e 5–7 da seção 21.5?** (L12)
- *Recomendação (a lacuna 4 é respondida pela correção de linguagem 31 + 5):*
  - 1: U-18, U-27, U-31 e U-32 registrados como IDs retirados;
  - 2: renomear as notas como NT-B01 e NT-C01, só na documentação;
  - 3: rastrear U-08 até RF05 via US-007;
  - 5: manter RF13 e RNF03 como transversais;
  - 6: não padronizar códigos de ator;
  - 7: aceitar a correspondência UC-G ↔ U-XX de 27/10, com ressalvas.
- *Alternativas:* aceitar a recomendação por item ou indicar outra solução.
- *Consequência:* encerra a L12.
- *Artefatos:* `projeto.md` 21.5 e 22.

**D-12 — Haverá classificação de prioridade e estabilidade dos requisitos (D8)?** (L10)
- *Alternativas:*
  - (a) MoSCoW, decidida por Kauã;
  - (b) nenhuma classificação, com justificativa (escopo único da V1).
- *Recomendação:* **(a)**, registrada no GitHub.
- *Consequência:* (b) deixa as características "priorizado" e "estável" parciais.
- *Artefatos:* `caracteristicas_requisitos.md`, seção 8; capítulo 11.

#### Grupo C — Protótipo (L17)

**D-13 — Qual é a versão definitiva do protótipo e como resolver as divergências da seção 15.6?** (L17)
- *Itens:*
  - (a) versão: A (canônica), B (página de correções) ou C;
  - (b) destino de N03: **já definido pela fonte** (regra de N03: "T05 ou T07, conforme o registro apresentado"); falta só alinhar o catálogo e a integridade, por PR;
  - (c) telas de US-012/US-013: T04, com E06/E07;
  - (d) atualizar o `SCREEN_STATES.md`;
  - (e) rótulo "TARGET";
  - (f) achados R4O-03, 04, 08 e 09.
- *Recomendação:*
  - (a) **B**, a única com os fluxos de troca e administração verificados, mesclando os PR #127/#137 depois de revisão;
  - (b) não exige decisão, só o alinhamento documental;
  - (c) T04;
  - (d) atualizar por PR;
  - (e) manter;
  - (f) registrar como limitações do protótipo.
- *Consequência:* sem (a), a demonstração continua apoiada numa versão não oficializada.
- *Artefatos:* Figma; PRs #127/#137; `projeto.md` 14.7 e 15.6.

#### Grupo D — Documentação e entrega (L06, L15, L22, L24, L28, L32, L33)

**D-14 — Destino do dicionário preliminar e do PR #126?** (L22)
- *Alternativas:*
  - dicionário: (a) marcar como histórico, com remissão ao dicionário físico, ou (b) atualizar;
  - PR #126: (c) usar como fonte analítica sem merge, (d) mesclar ou (e) fechar.
- *Recomendação:* **(a) + (c)**.
- *Consequência:* encerra a L22.
- *Artefatos:* `DICIONARIO_DE_DADOS_V1.md`; PR #126.

**D-15 — A equipe aprova a matriz de rastreabilidade técnica como está?** (L24, L28)
- *Contexto:* vínculos por grupo, FK ↔ associação (24/24), tela → atributo (seção 9) e 4 tabelas sem classe.
- *Alternativas:* (a) aprovar por grupo, sem vínculo caso → classe item a item, e classificar as 4 tabelas como lacunas aceitas do esboço seletivo; (b) exigir vínculo item a item.
- *Recomendação:* **(a)**.
- *Consequência:* (a) encerra L24 e L28; (b) abre uma nova rodada técnica.
- *Artefatos:* `MATRIZ_RASTREABILIDADE_TECNICA.md`; capítulo 22.

**D-16 — Formato editável da entrega (D6)?** (L32)
- *Alternativas:* (a) SQL + `.mwb` + PNG atuais + links do Figma; (b) também PDF ou SVG das pranchas; (c) arquivo `.fig`.
- *Recomendação:* **(a)**, e (b) se o professor pedir arquivo (ver P-05).
- *Consequência:* encerra a L32.
- *Artefatos:* `img/`, `arquivos/`, `MANIFESTO_ENTREGA_ACADEMICA.md`.

**D-17 — Licença do projeto (D10)?** (L33)
- *Alternativas:* (a) licença aberta, com nome da licença, titulares e ano; (b) nenhuma licença aberta (todos os direitos reservados).
- *Recomendação:* decisão expressa; nenhum `LICENSE` é criado sem ela.
- *Consequência:* encerra a L33.
- *Artefatos:* README; `LICENSE` (só em a).

**D-18 — Uma cópia da RFP será versionada?** (L06)
- *Alternativas:* (a) versionar a cópia arquivada, se houver autorização; (b) manter só a referência à cópia do AVA (R69).
- *Recomendação:* **(b)**, por não haver autorização para publicar material acadêmico integral. A correspondência com o AVA vigente fica com o professor (P-06).
- *Consequência:* encerra a parte da L06 que cabe à equipe.
- *Artefatos:* `FONTES_ACADEMICAS_AVA_M3.md`; capítulo 6.

**D-19 — Como tratar sistemas similares, viabilidade e suposições de negócio?** (L15)
- *Alternativas:*
  - L15-A: (a) validar a comparação existente;
  - L15-B: (b) tratamento qualitativo, sem dados econômicos, com revisão de segurança e LGPD declarada como pendente (DB-018);
  - L15-C: (c) a equipe fornece as suposições.
- *Recomendação:* (a) + (b) + (c).
- *Consequência:* encerra a L15 sem inventar números.
- *Artefatos:* capítulos 7 (sistemas similares), 8 (suposições) e 9 (viabilidade) do `projeto.md`.

#### G.1.1 Ações de execução da equipe (sem decisão técnica)

| ID | Ação |
|---|---|
| L25 | Comentários com links das entregas, parecer do revisor e checklists nas issues da M3; atribuição e movimentação das #274–#278 (feitos pelas pessoas, não pelos agentes) |
| L29 | Ensaio cronometrado, teste em projetor, aprendizados do slide 22, aprovação da equipe |
| L30 | Avaliação 360° coletiva |
| L35 | Cada integrante confirma o próprio nome completo |
| L20, L23 | Leitura das pranchas e dos recortes DB em projetor (a revisão técnica está concluída) |

### G.2 Questões para o professor ou o AVA

| ID | Pergunta | Pendência |
|---|---|---|
| P-01 | O calendário (monitoria 01/12, entrega 08/12, avaliação 15/12) é definitivo? | L02 |
| P-02 | Houve ou haverá parecer formal sobre os modelos (UML e banco)? | L03 |
| P-03 | Como regularizar a criação concentrada das issues numa só conta na M2 e na M3? O fechamento nativo deve ocorrer na monitoria ou depois dela, e como tratar o fechamento revertido da #34? | L25, L26 |
| P-04 | Para a pergunta 4 da revisão cruzada, bastam as máquinas das classes cujo estado governa regras (troca, tarefa, anexo e, depois de decidido, plantão), com justificativa para rede e auditoria? Estados sem evento documentado podem ficar fora do diagrama, com nota? | L19 |
| P-05 | Qual formato editável é esperado na entrega? | L32 |
| P-06 | A RFP da cópia arquivada (R69) corresponde à versão vigente no AVA? | L06 |
| P-07 | Para a pergunta 1, as 5 US cobertas por notas sistêmicas (notificações e bloqueio auditado) são aceitas sem caso de uso próprio? Para a pergunta 2, a classificação tela → atributo (persistido, derivado, contextual, interface) é aceita? | L20, L24 |
| P-08 | Qual regra de pontuação vale para Processos: a da oficina ou a da rubrica (R67 §9.1 × R70)? | L26 |
| P-09 | Há exigência de participação oral de todos os integrantes? A equipe escolheu apresentador único | L29 |
| P-10 | O resumo `diretrizes-professor.md` pode ser usado como referência, dado que diverge do HTML da Unidade 4 (PDF como fonte; cinco perguntas × quatro)? | L05 |

### G.3 Prioridades para a monitoria

**Perguntas indispensáveis para a Monitoria 3 (01/12/2026)**, em ordem:

1. **P-04:** as quatro máquinas produzidas (MT-01 a MT-04), com ausências justificadas para `RedeCuidado` e `Auditoria`, atendem à revisão cruzada? (As questões técnicas de encerramento temporal e de permissões foram decididas em DC-01 a DC-03 e saíram da pauta.)
2. **P-07:** aceitação das notas sistêmicas e da classificação tela → atributo.
3. **P-03:** regularização das issues e momento do fechamento nativo.
4. **P-05:** formato editável esperado.
5. **P-01:** confirmação do calendário.
6. **P-09:** participação oral.

**Prioridades das pendências:**
1. **P0:** L29/L04 (validar a apresentação), L17 (D-13), L25 (regularização e P-03), L30 (360°), L08/L31 (cliente, C-02), L02 (P-01).
2. **P1:** L19 (D-01–D-05), L13 (D-07), L09 (D-08, D-10), L12 (D-11), L10 (D-12), L22 (D-14), L24/L28 (D-15), L32 (D-16), L26, L35, L06/L07/L11, L15, L20, L23.
3. **P2:** L03, L05, L27, L33 (D-17), L21, L34.

### G.4 Questões para a cliente

| ID | Pergunta | Pendência |
|---|---|---|
| C-01 | Quais dados da cliente e de outros stakeholders podem ser publicados na documentação? | L07 |
| C-02 | A avaliação da cliente já ocorreu? Se não, quando pode ser feita, e com que registro (data e autoria)? | L08, L31 |
| C-03 | O conjunto de RF e RNF atende à necessidade da cliente? Validação registrada com data | L11 |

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

### H.2 Resultado da Rodada 4O (29/11/2026)

A revisão técnica foi concluída, e o que resta depende de pessoas. **Nenhuma pendência foi encerrada**: os 35 IDs foram preservados, e os critérios originais dependem de decisão, projetor ou validação. A conclusão documental **não** fica condicionada à homologação docente; as validações docentes são opcionais, salvo quando o próprio critério as exige.

| Pendência | Revisão técnica (agentes) | Validação humana pendente |
|---|---|---|
| L19 | Concluída: fundamentação (4N) e especificações preliminares MT-01 a MT-04 (4O) | Decisões D-01 a D-05; autorização para desenhar |
| L20 | Concluída: pranchas (4N), tela → atributo e SQ-IDEM especificado (4O) | Leitura em projetor; D-06; D-09 |
| L23 | Concluída (4N) | Leitura em projetor |
| L24/L28 | Vínculos, FK ↔ associação e tela → atributo documentados | D-15 |
| L09, L10, L12, L13, L17, L22, L32, L33, L06, L15 | Perguntas objetivas com alternativas e recomendação (G.1) | Respostas da equipe |
| L02, L03, L05 e questões UML | Perguntas ao professor (G.2); lista curta para 01/12 (G.3) | Monitoria 3 |
| L07, L08/L31, L11 | Perguntas à cliente (G.4) | Cliente |

Achados novos R4O-01 a R4O-14: [revisão técnica, seção 13](REVISAO_TECNICA_UML_E_BANCO_M3.md#13-achados-da-rodada-4o). **Próximas rodadas técnicas só depois das respostas:** desenhar as máquinas e o SQ-IDEM e aplicar as correções de protótipo e de documentação que forem decididas.

### H.3 Resultado da Rodada 4P (29/11/2026)

Execução das decisões autorizadas pelo usuário (D-01 a D-19). **10 pendências encerradas**, cada uma com o critério original satisfeito; 21 continuam abertas. Os 35 IDs foram preservados. A homologação docente **não** foi tratada como condição universal; quando o critério pedia "decisão registrada" ou "revisão registrada", o registro bastou, e as validações humanas restantes foram transferidas para o ID que já as cobre.

| ID | Antes | Depois | Evidência | Justificativa |
|---|---|---|---|---|
| L09 | ABERTA (ressalvas sem decisão) | RESOLVIDA COM EVIDÊNCIA | D-08 (RC-07); D-10; `caracteristicas_requisitos.md` §7.3 | Critério "decisão registrada para cada ressalva" satisfeito |
| L10 | ABERTA (sem decisão D8) | RESOLVIDA COM EVIDÊNCIA | D-12; `caracteristicas_requisitos.md` §8.1 | Critério "decisão registrada; classificação só depois dela": decisão de Kauã registrada e classificação preliminar feita depois; validação em L11 |
| L12 | ABERTA (lacunas 1–7) | RESOLVIDA COM EVIDÊNCIA | D-11; `projeto.md` §21.5 | Critério "lacunas decididas e registradas" satisfeito, sem alterar fontes |
| L19 | ABERTA (fundamentação e especificações prontas) | RESOLVIDA COM EVIDÊNCIA | D-01; MT-01 a MT-04 (`8093:3326`, `8094:3326`, `8095:3326`, `8095:3364`); `img/uml/m3-4p/` | Critério "decisão registrada" satisfeito; os diagramas foram produzidos |
| L20 | ABERTA (revisão concluída, faltava projetor) | RESOLVIDA COM EVIDÊNCIA | Revisão técnica §3, §9, §14; SQ-IDEM (`8096:3326`) | Critério "revisão registrada" satisfeito; a leitura em projetor é teste da apresentação (L29) |
| L22 | ABERTA (decisões pendentes) | RESOLVIDA COM EVIDÊNCIA | D-14; `DICIONARIO_DE_DADOS_V1.md`; `projeto.md` §16.5 | Critério "decisões registradas" satisfeito |
| L23 | ABERTA (revisão concluída, faltava projetor) | RESOLVIDA COM EVIDÊNCIA | Revisão técnica §5 (79 FKs), auditada | Critério "revisão registrada" satisfeito; estrutura física inalterada; projetor em L29 |
| L24 | ABERTA (aprovação pendente) | RESOLVIDA COM EVIDÊNCIA | D-15; matriz técnica §4, §8 e §9; `projeto.md` §22.11 | Critério "vínculos aprovados com fonte explícita": estrutura aprovada pelo usuário; sem homologação de cada vínculo |
| L28 | ABERTA (dependia da L24) | RESOLVIDA COM EVIDÊNCIA | L24 | Critério "encerrada junto com a L24" |
| L32 | ABERTA (D6 pendente) | RESOLVIDA COM EVIDÊNCIA | D-16; `MANIFESTO_ENTREGA_ACADEMICA.md`; `arquivos/SHA256SUMS` (95 arquivos) | Critério "arquivos versionados no formato decidido" satisfeito; confirmação docente em P-05 |
| L13 | ABERTA | ABERTA (parcial) | Matriz O-01 a O-29 | DC-02 e DC-03 envolvem permissões sensíveis sem fonte suficiente; não foram concedidas |
| L17 | ABERTA | ABERTA (parcial) | `projeto.md` §15.7; página `8098:3326` | A versão B é candidata; a oficialização exige revisão e teste |
| L06, L11, L15, L27, L29, L33 | ABERTA | ABERTA (com avanço registrado) | Registro B | Dependem da cliente, do professor ou de decisão coletiva |

**Pendências exclusivamente humanas (não executadas pelos agentes):**
- confirmação do calendário (L02); parecer docente (L03);
- validação e avaliação da cliente (L07, L08, L11, L31);
- autoavaliação 360° (L30); nomes completos (L35);
- aprendizados reais, ensaio de Henrique e teste em projetor (L29);
- regularização acadêmica das issues (L25, L26); aprovação coletiva; licenciamento (L33).

### H.4 Resultado da Rodada 4P.1 (30/11/2026)

Saneamento das regressões apontadas na auditoria da 4P; decisões DC-01 a DC-03 autorizadas pelo usuário.

| ID | Antes | Depois | Evidência | Justificativa |
|---|---|---|---|---|
| L13 | ABERTA (parcial: DC-02 e DC-03 pendentes) | RESOLVIDA COM EVIDÊNCIA | DC-02, DC-03; matriz O-01 a O-29; `projeto.md` §21.7 | Critério "regra de permissão registrada" (e, no capítulo, "sem operação sensível pendente") satisfeito; a integração canônica é etapa posterior, fora do critério |
| L17 | ABERTA (parcial) | ABERTA (parcial) | `projeto.md` §15.7.1; página `8098:3326` | Regressões recuperadas e testadas estruturalmente; falta oficializar a versão candidata após o teste humano |
| L19, L20 | RESOLVIDAS | RESOLVIDAS (reforçadas) | Revisão técnica §15; pranchas reexportadas | Notação inicial corrigida, DC-01 incorporada e limites transacionais explícitos; os critérios continuam satisfeitos |
| L27 | ABERTA | ABERTA | Capítulos 15, 18, 21 e 24 atualizados | Ainda depende de L06, L07, L15, L25 e L26 |

**Pendências restantes (20 abertas), consolidadas:**

| Categoria | IDs e itens |
|---|---|
| Aprovação coletiva das regras candidatas | RC-01 a RC-07, CC-01 a CC-03, DC-01 a DC-03, matriz O-01 a O-29 e V1.1/MIG-01: integradas na branch do PR #140 (Rodadas 4P.2 e 4P.3); falta revisão e merge (não são IDs L) |
| Obrigações da equipe | L05 (validar o resumo da aula), L06 (correspondência da RFP), L15 (L15-A e L15-C), L17 (teste humano do protótipo candidato), L27, L33 (licença) |
| Obrigações individuais | L30 (avaliação 360°), L35 (nomes completos), L29 (aprendizados reais de cada integrante) |
| Validação e avaliação da cliente | L07, L08, L11, L31 |
| Esclarecimentos do professor | L02 (calendário), L03 (parecer), P-03 a P-10 da pauta G.2 |
| Regularização acadêmica | L25, L26 (issues, checklists, pareceres e fechamentos nativos no GitLab, feitos pelas pessoas) |
| Ensaio | L29, L04 (ensaio cronometrado de Henrique, teste em projetor, leitura das pranchas e aprovação) |
| Auditoria definitiva | Auditoria independente do ChatGPT sobre as Rodadas 4P e 4P.1; L21 e L34 seguem só como acompanhamento |

### H.5 Resultado da Rodada 4P.2 (30/11/2026)

**Situação:** a parte técnica está concluída; **nenhum critério novo de encerramento foi atendido** nesta rodada. Continuam 15 resolvidas e 20 abertas, com os 35 IDs preservados. A integração das regras candidatas e a validação da MIG-01 não encerram IDs, porque nenhum critério original depende delas.

| Classe | IDs |
|---|---|
| **Bloqueadoras da entrega** (obrigatórias pela rubrica) | L29/L04 (ensaio, projetor, aprendizados, aprovação), L30 (360°), L08/L31 (avaliação da cliente), L02 (calendário), L25 (regularização das issues) |
| **Validações humanas** | L17 (teste do protótipo candidato), L11 e L07 (cliente), L05, L06, L15, L33, L35 (equipe e integrantes), L03 (professor) |
| **Acompanhamento ou fora do escopo da FS I** | L26 (métricas após fechamentos nativos), L27 (consolidação dependente), L21 (comportamento da aplicação), L34 (CI) |

### G.5 Pauta curta da Monitoria 3 (01/12/2026)

| Grupo | Itens |
|---|---|
| **Perguntas indispensáveis ao professor** | (1) As máquinas MT-01 a MT-04 e a SQ-IDEM, com as regras candidatas autorizadas por um integrante, podem constar como modelagem da entrega, com a integração coletiva registrada como pendente? (2) Como regularizar a criação concentrada das issues e quando fazer os fechamentos nativos (L25, L26)? (3) Qual formato editável é esperado, e a V1.1 candidata sem `.mwb` é aceitável (P-05)? (4) O calendário é definitivo (L02)? (5) Todos devem falar na apresentação? |
| **Ações da equipe** | Decidir a integração coletiva das regras candidatas (merge do PR #140 após revisão); validar o resumo da aula (L05); confirmar a RFP (L06); L15-A e L15-C; licença (L33) |
| **Informações da cliente** | Dados autorizados (L07); avaliação (L08/L31); validação dos requisitos e da classificação preliminar (L11) |
| **Testes humanos** | Checklist do protótipo candidato (`projeto.md` §15.7.1 e §15.7.2), inclusive a jornada da Pessoa Idosa; leitura das pranchas em projetor |
| **Regularização das issues** | Comentários com links, pareceres, checklists e movimentação das #274–#278, feitos pelas pessoas (L25) |
| **Avaliações** | 360° coletiva (L30); avaliação da cliente (L08/L31) |
| **Ensaio de Henrique** | Ensaio cronometrado, teste em projetor e aprendizados reais no slide 22 (L29) |

### G.6 Mudanças necessárias na apresentação e no roteiro (executadas na Rodada 4P.4)

> **Situação (30/11/2026):** as mudanças abaixo foram executadas na Rodada 4P.4, com a numeração nova (24 slides; o antigo slide 12 passou a 13, o 14 a 15, o 18 a 19 e o 23 a 24). A versão anterior foi preservada nas páginas `36:2` e `36:940` do Figma.

| Slide | Situação atual | Mudança decorrente da integração |
|---|---|---|
| 7 · Pedir, responder, assumir, registrar (demonstração) | Link do protótipo aponta para a versão B do arquivo protegido (`tcyj2…`, `6223-6364`); o roteiro cita E06, E07, E16 e o 409 como estado | Decidir se a demonstração usa a página candidata (`8098:3326`, pontos de partida da §15.7.2). Ajustar a fala: o 409 é **resultado** de operação; mencionar cancelamento e invalidação; o aceite passa pela N01 |
| 11 · Aceitar, recusar ou conflito de versão | SQ-02: aceitar, recusar ou 409 | Acrescentar uma nota curta: após RC-02, uma solicitação obsoleta é **invalidada** (CANCELADA), e o 409 vale para a resposta concorrente |
| 14 · B · Plantões e trocas | Recorte DB-B com a V1 (`ck_troca_status`) | Se a equipe adotar a V1.1, citar MIG-01 (motivo e origem do encerramento) e o encerramento temporal derivado; caso contrário, manter e responder em perguntas |
| 12 e 18 · Modelo relacional e integridade | 34 tabelas, 79 FKs (V1) | Manter os números da V1; se mencionar a V1.1, usar 34/81/56 e deixar claro que é candidata |
| 23 · O que entregamos | Sem máquinas de estados | Acrescentar MT-01 a MT-04 e SQ-IDEM (modelagem complementar) |
| Reserva | 15 telas de apoio | Opcional: acrescentar MT-01, MT-03 e SQ-IDEM como reserva para perguntas |

### H.6 Congelamento técnico (Rodada 4P.3, 30/11/2026)

**Situação:** a construção técnica da M3 está **congelada**. O último bloqueio técnico (modelo Workbench da V1.1) foi resolvido. Nenhum ID foi encerrado: continuam 15 resolvidas e 20 abertas, e as pendências restantes dependem de pessoas.

**Entregáveis produzidos e versões:**

| Entregável | Versão | Localização |
|---|---|---|
| Documento acadêmico | 25 capítulos, PR #140 (Draft) | [`projeto.md`](projeto.md) |
| Requisitos | Baseline: 30 RF, 3 RNF, 36 US, 125 critérios; 3 critérios complementares candidatos | capítulo 13; `docs/01_REQUIREMENTS/` |
| Regras e permissões | RC-01 a RC-07, DC-01 a DC-03, O-01 a O-29 (candidatas integradas na branch) | [DECISOES](DECISOES_E_REGRAS_CANDIDATAS_M3.md) §7 |
| UML | 6 pranchas gerais, 19 artefatos da M2, MT-01 a MT-04 e SQ-IDEM | `img/uml/` |
| Banco histórico | V1: SQL e `.mwb`, 34/79/50, seis vistas | `arquivos/sql/`, `arquivos/workbench/`, `img/banco/` |
| Banco candidato | V1.1 (MIG-01): SQL, `.mwb`, extração física, seis vistas, 34/81/56 | `arquivos/sql/v1-1-candidata/`, `arquivos/workbench/v1-1-candidata/`, `img/banco/v1-1-candidata/` |
| Protótipo candidato | Figma de trabalho, página `8098:3326`, 9 jornadas com ponto de partida | §15.7.1 e §15.7.2 |

**Validações realizadas:**
- **V1.1:** migração e importação do zero com estrutura efetiva idêntica; 20/20 + 2/2 e precondição PC1 em MySQL 8.0.46 e 8.4.11; Workbench × SQL com 0 diferenças e 81/81 cardinalidades; layout das seis vistas preservado.
- **Protótipo:** 984/984 arestas da versão B preservadas (teste estrutural); jornada da Pessoa Idosa sem rotas de escrita.
- **Pacote:** links internos, checksums do pacote, contagens da baseline e validador do projeto.

**Limitações:**
- O modelo Workbench não guarda CHECKs; os 56 são verificados só no SQL.
- O recorte DB-B (Figma protegido) continua V1.
- O protótipo não teve navegação ao vivo.
- A varredura temporal foi testada só em SQL; a aplicação não foi alterada.

**Pendências humanas:** L17 (teste do protótipo), L05, L06, L15, L33, L35, L11, L07, L03 e a aprovação coletiva das regras candidatas e da V1.1 (merge do PR #140).

**Bloqueadores reais da entrega:** L29/L04 (ensaio de Henrique, projetor, aprendizados, aprovação), L30 (360°), L08/L31 (avaliação da cliente), L02 (calendário) e L25 (regularização das issues). Não há bloqueador técnico aberto.

### H.7 Reavaliação dos 35 IDs (Rodada 4P.4, 30/11/2026)

Nenhum critério original de encerramento foi atendido nesta rodada: continuam **15 resolvidas e 20 abertas**. A sincronização produziu insumos (protótipo exportado, apresentação e roteiro atualizados), mas os critérios dependem de pessoas.

| Classe | IDs | Situação |
|---|---|---|
| Resolvidas com evidência | L01, L09, L10, L12, L13, L14, L16, L18, L19, L20, L22, L23, L24, L28, L32 | Mantidas; L19/L20 reforçadas pelos diagramas candidatos e L23 pela V1.1 |
| Bloqueadoras da entrega (dependem de pessoas) | L29/L04 (ensaio cronometrado, projetor, aprendizados, aprovação), L30 (360°), L08/L31 (avaliação da cliente), L02 (calendário), L25 (regularização das issues pelas pessoas) | Abertas; a apresentação e o roteiro estão prontos para o ensaio |
| Validações humanas | L17 (teste humano do protótipo candidato), L05, L06, L15, L33, L35 (equipe), L07, L11 (cliente), L03 (professor) | Abertas |
| Aprovação coletiva | Regras candidatas, V1.1 e diagramas candidatos (merge do PR #140) | Pendente (não é ID L) |
| Acompanhamento | L26 (métricas após fechamentos nativos), L27 (capítulos que dependem de L06, L07, L15, L25, L26) | Abertas |
| Fora do escopo da FS I | L21 (comportamento da aplicação), L34 (CI) | Só acompanhamento |

### H.8 Auditoria individual dos diagramas (complemento da Rodada 4P.4, 30/11/2026)

- **Resultado:** os 7 achados da auditoria parcial foram corrigidos. Os defeitos visuais dos originais protegidos foram corrigidos em candidatos `-C`. Inventário: [AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md).
- **Decisão da equipe:** adotar ou não os candidatos de correção visual no lugar dos originais (vale no merge do PR #140).
- **Nenhum ID de pendência muda de estado:** continuam pendentes o teste humano do protótipo, a aprovação coletiva e a validação da cliente.
