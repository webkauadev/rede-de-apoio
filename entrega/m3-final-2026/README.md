# Rede de Apoio a Cuidadores de Idosos — Documentação Final (M3)

> 🚧 **Material EM CONSTRUÇÃO.** Este diretório reúne a documentação acadêmica da Milestone 3. Nas fontes consultadas, **não foi localizada** comprovação de homologação pelo professor nem evidência verificável da avaliação pela cliente. Nenhuma seção deve ser lida como pronta ou aprovada sem a evidência indicada nela. Ver [Controle de pendências e prontidão para entrega](#controle-de-pendências-e-prontidão-para-entrega).

## Identificação

| Item | Valor |
|---|---|
| Projeto | Rede de Apoio a Cuidadores de Idosos |
| Disciplina | Fábrica de Software I — IFRO |
| Entrega | Milestone 3 (Final), 2026 |
| Repositório canônico | [webkauadev/rede-de-apoio](https://github.com/webkauadev/rede-de-apoio) |
| Processo acadêmico (Kanban) | GitLab institucional `fabrica-de-software-i-2026/projeto6` |
| Cliente | Giulia — identificada na RFP da disciplina (cópia arquivada do AVA; ver [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md)) |
| Base documental desta versão | `main` @ `51bb001d925aa1962a56772caf6618a6a05d48f1` |
| Data desta versão | 2026-11-28; atualizada na Rodada 4M em 2026-11-29 |

## Equipe

| Integrante | Nome de exibição no GitLab institucional | Usuário |
|---|---|---|
| David | David Balbino | `david-balbino` |
| Ruan | Ruan Nogueira | `ruan-nogueira` |
| Henrique | Henrique Bonatto | `henrique-bonatto` |
| Kauã Fernandes | Kaua Fernandes | `kaua-fernandes` |

Fonte: lista de membros do projeto `fabrica-de-software-i-2026/projeto6`, coletada em 28/11/2026 (somente leitura). São os nomes cadastrados no GitLab; não foi confirmado que sejam os nomes completos.

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIA L35.** Cada integrante deve confirmar o próprio nome completo; nenhum dado foi inventado, e matrícula e contato não foram buscados. Controle: [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).

Os registros históricos do repositório (registries, issues e validador) grafam "Rhuan". A grafia correta, confirmada pela equipe, é **Ruan**, e é a usada nesta documentação.

## Objetivo da entrega M3

Consolidar em um documento acadêmico único a análise, os requisitos, a prototipagem, a modelagem UML, a modelagem do banco de dados e o processo do projeto. Os critérios de avaliação da M3 foram conferidos nas Diretrizes GERAIS (R67 §9.1):

| Critério | Pontos |
|---|---:|
| Documentação do Projeto | 40 |
| Diagramas UML | 20 |
| Modelagem do Banco de Dados | 10 |
| Processos | 5 |
| Apresentação | 15 |
| Auto-avaliação | 5 |
| Nota do Cliente | 5 |
| **Total** | **100** |

A Fábrica de Software I prioriza análise, documentação, requisitos, modelagem e processo. A implementação do aplicativo não faz parte desta entrega.

**Fonte:** Diretrizes GERAIS §9.1 (R67), cópia arquivada do AVA conferida em 2026-11-28 ([FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md)). A cópia pode não refletir alterações posteriores no AVA. **L01 resolvida com evidência.**


## Relação com as fontes canônicas

- **Este documento não é fonte de requisitos.** RF, RNF, User Stories, critérios de aceite e regras de negócio continuam canônicos em `docs/` na `main`. O `projeto.md` os apresenta e referencia, sem criá-los, alterá-los, reclassificá-los ou renumerá-los.
- Em caso de divergência entre este documento e a fonte canônica, **prevalece a fonte canônica**, e a divergência deve ser registrada como pendência.
- O **GitHub** é a fonte dos requisitos e dos artefatos técnicos (UML documental, SQL, Workbench).
- O **Figma** (`tcyj2fkTXei2CJbqaRxqCp`) é a fonte do protótipo visual e das pranchas UML.
- O **GitLab institucional** é obrigatório para comprovar academicamente o processo Kanban. Os dados foram coletados em 28/11/2026 (somente leitura) e estão nos capítulos 10 e 23 e em [RASTREABILIDADE_GITLAB_M3.md](RASTREABILIDADE_GITLAB_M3.md); a regularização acadêmica das tarefas continua pendente (L25).
- O planejamento desta documentação está no PR #139 ([arquitetura](https://github.com/webkauadev/rede-de-apoio/blob/2936b8b347e3aa99403e2e6181840d9692e4eed1/docs/08_MILESTONE/M3_2026/ARQUITETURA_DA_DOCUMENTACAO_FINAL.md) e [decisões e bloqueios](https://github.com/webkauadev/rede-de-apoio/blob/2936b8b347e3aa99403e2e6181840d9692e4eed1/docs/08_MILESTONE/M3_2026/DECISOES_E_BLOQUEIOS.md), revisão `2936b8b`). Esse PR **ainda não está mesclado** à `main`.

## Índice e situação das seções

Legenda:

- **Documentada:** conteúdo redigido a partir de fontes versionadas. **Não significa** pronto para entrega, homologado ou aprovado.
- **Parcialmente documentada:** há texto sustentado por fontes, mas falta parte do conteúdo previsto.
- **Pendente:** apenas a pendência e as fontes previstas estão identificadas. Nenhum capítulo está nessa situação.

"Documentada" não significa aprovada nem pronta. Uma seção pode estar documentada e ainda ter pendências registradas em [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md).

| # | Capítulo | Situação |
|---|---|---|
| 1 | [Resumo do projeto](projeto.md#1-resumo-do-projeto) | Documentada |
| 2 | [Introdução](projeto.md#2-introdução) | Documentada |
| 3 | [Propósito do documento](projeto.md#3-propósito-do-documento) | Documentada |
| 4 | [Concepção do sistema](projeto.md#4-concepção-do-sistema) | Documentada |
| 5 | [Descrição geral](projeto.md#5-descrição-geral) | Documentada |
| 6 | [Usuários, papéis e stakeholders](projeto.md#6-usuários-papéis-e-stakeholders) | Parcialmente documentada (faltam os stakeholders) |
| 7 | [Abrangência e sistemas similares](projeto.md#7-abrangência-e-sistemas-similares) | Parcialmente documentada (abrangência e comparação com 3 sistemas, todos com referência oficial; validação da equipe pendente; L15-A) |
| 8 | [Suposições e dependências](projeto.md#8-suposições-e-dependências) | Parcialmente documentada (faltam as suposições de negócio) |
| 9 | [Estudo de viabilidade](projeto.md#9-estudo-de-viabilidade) | Parcialmente documentada (técnica, operacional e legal documentadas; econômica sem dados; conclusão condicional; L15-B) |
| 10 | [Metodologia Kanban](projeto.md#10-metodologia-kanban) | Parcialmente documentada (M3: coleta de 28/11/2026; semestre M1–M3: coleta de 29/11/2026, seção 10.6; regularização pendente, L25) |
| 11 | [Requisitos funcionais](projeto.md#11-requisitos-funcionais) | Documentada (transcrição integral; análise de qualidade em [caracteristicas_requisitos.md](caracteristicas_requisitos.md)) |
| 12 | [Requisitos não funcionais](projeto.md#12-requisitos-não-funcionais) | Documentada (transcrição integral; análise de qualidade em [caracteristicas_requisitos.md](caracteristicas_requisitos.md)) |
| 13 | [User Stories](projeto.md#13-user-stories) | Documentada (transcrição integral de 36 US e 125 critérios aprovados; análise de qualidade em [caracteristicas_requisitos.md](caracteristicas_requisitos.md)) |
| 14 | [Prototipagem](projeto.md#14-prototipagem) | Documentada (base: snapshot de 2026-10-09 com 17 telas e 9 estados; conferido com o Figma atual na Rodada 4L, seção 14.7; imagens históricas e atuais em img/prototipo e Site Map em img/sitemap) |
| 15 | [Fluxos do protótipo](projeto.md#15-fluxos-do-protótipo) | Parcialmente documentada (protótipo candidato com correções R4O-01 a R4O-10 e regressões recuperadas na Rodada 4P.1: 984/984 arestas da versão B preservadas, seção 15.7.1; teste humano e oficialização pendentes, L17) |
| 16 | [Modelo lógico e físico do banco de dados](projeto.md#16-modelo-lógico-e-físico-do-banco-de-dados) | Parcialmente documentada (modelo físico, EER editável com 6 diagramas, DB-G/EER-G e índice DB/EER da M2 documentados; dicionário físico das 34 tabelas em DICIONARIO_DE_DADOS_V1.md (Rodada 4J); validação acadêmica e decisões sobre o dicionário preliminar e o PR #126 pendentes) |
| 17 | [Diagramas de atividades](projeto.md#17-diagramas-de-atividades) | Documentada (AT-G e as máquinas de estados MT-01 a MT-04 da Rodada 4P, com PNG e SVG em img/uml/m3-4p; validação acadêmica pendente, sem homologação) |
| 18 | [Diagramas de sequência](projeto.md#18-diagramas-de-sequência) | Documentada (SQ-01/02/03, SQ-G e SQ-IDEM da Rodada 4P; validação acadêmica pendente, sem homologação) |
| 19 | [Diagramas de classes](projeto.md#19-diagramas-de-classes) | Parcialmente documentada (CL-01/02/03 e CL-G exportados no estado atual em img/uml (Rodada 4K); validação pendente) |
| 20 | [Diagramas de casos de uso](projeto.md#20-diagramas-de-casos-de-uso) | Parcialmente documentada (UC-01/02/03 e UC-G exportados no estado atual em img/uml (Rodada 4K); validação pendente) |
| 21 | [Especificação dos casos de uso](projeto.md#21-especificação-dos-casos-de-uso) | Documentada (inventário e matriz preliminar; **32 de 32 casos formalmente especificados**: domínio A 11, B 9, C 12; lacunas da seção 21.5 e pendências por caso em aberto) |
| 22 | [Matrizes de rastreabilidade](projeto.md#22-matrizes-de-rastreabilidade) | Parcialmente documentada (requisito ↔ US ↔ tela/estado ↔ caso/nota; classes CL-G e banco documentados em 22.7–22.9; matriz técnica consolidada em MATRIZ_RASTREABILIDADE_TECNICA.md (Rodada 4J); aprovação dos vínculos e homologação pendentes) |
| 23 | [Processos e métricas](projeto.md#23-processos-e-métricas) | Parcialmente documentada (coleta consolidada do semestre em 29/11/2026, seções 23.6–23.10; coleta de 28/11 preservada como histórico; Throughput por fechamentos definitivos 0, WIP e indicadores auxiliares com denominadores; Lead/Cycle Time oficiais aguardam fechamento definitivo, L26) |
| 24 | [Limitações e pendências](projeto.md#24-limitações-e-pendências) | Documentada (registro de acompanhamento: 35 IDs L01–L35, 20 abertos e 15 resolvidos com evidência; não substitui os capítulos incompletos) |
| 25 | [Referências](projeto.md#25-referências) | Parcialmente documentada (73 referências: 55 do repositório, conferidas, e 18 externas ou não versionadas, incluindo 3 páginas de sistemas similares e 4 fontes do AVA em cópia arquivada; material de aula e padrão bibliográfico pendentes) |

Resumo: **11** documentadas, **14** parcialmente documentadas e **0** sem redação.

**Histórico das rodadas:** os capítulos 11–13 foram transcritos dos YAML canônicos na Rodada 3A e verificados automaticamente contra a fonte. Os capítulos 14–15 foram redigidos na Rodada 4A, os capítulos 17–20 na Rodada 4B e o capítulo 16 na Rodada 4C, sem criar nem redesenhar diagramas e sem alterar SQL ou `.mwb`. O capítulo 21 recebeu o inventário na Rodada 4D.1 e a especificação formal dos 32 casos nas Rodadas 4D.2-A a 4D.2-C2. O capítulo 22 foi redigido nas Rodadas 4E.1 e 4E.2. Os capítulos 24 e 25, na Rodada 4F.1; os capítulos 7 e 9, nas Rodadas 4G e 4G.1. A Rodada 4H.1 incorporou as fontes do AVA e criou o roteiro da apresentação, e a 4H.2, a primeira versão visual em HTML. As missões M3-GITLAB-01 e M3-GITLAB-02 coletaram os dados do GitLab (somente leitura) e preencheram os capítulos 10 e 23 e a matriz das 24 issues. A Rodada 4L tornou os links do pacote independentes da estrutura do repositório e conferiu o protótipo com o Figma atual (L16 resolvida). A Rodada 4K organizou o pacote acadêmico (`img/`, `arquivos/` e manifesto) e exportou do Figma, só por leitura, as pranchas UML e o Site Map. A Rodada 4J produziu o dicionário físico e a matriz técnica e corrigiu as seções 22.7 e 22.9. A Rodada 4I saneou avisos históricos, separou a matriz GitLab em quatro dimensões, ajustou as métricas às definições da oficina de Kanban do AVA e criou a auditoria de conformidade. Na Rodada 4M, os capítulos 10 e 23 incorporaram o processo e as métricas do semestre (coleta de 29/11/2026), a apresentação consolidada foi registrada (L29) e as pendências receberam classificação operacional.

## Pacote acadêmico

Segue o modelo da disciplina: `README.md`, `projeto.md`, `caracteristicas_requisitos.md`, [`img/`](img/) (protótipo, Site Map, diagramas UML e EER) e [`arquivos/`](arquivos/) (SQL e modelo Workbench, com [`SHA256SUMS`](arquivos/SHA256SUMS)). Os links locais funcionam numa cópia isolada da pasta (teste da Rodada 4L: 844 links locais, nenhum para fora do pacote). As fontes canônicas não duplicadas são citadas por permalink fixado em `main` @ `51bb001`, o que exige acesso online ao GitHub. A apresentação HTML ainda referencia 7 imagens de `../sql-eer/`, a tratar na reconstrução visual. **Nada foi publicado no GitLab**; a publicação depende de autorização expressa. Não há `LICENSE` (L33). Inventário completo em [MANIFESTO_ENTREGA_ACADEMICA.md](MANIFESTO_ENTREGA_ACADEMICA.md).

## Acervo central do projeto

O diretório [`acervo/`](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/README.md) do repositório reúne e cataloga os artefatos de todo o semestre. É auxiliar: **não substitui** este pacote acadêmico nem as fontes canônicas, e os links abaixo são permalinks fixados no commit `0a1c33f`.

| Recurso | Uso |
|---|---|
| [Índice para agentes](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/INDICE_PARA_AGENTES.md) | Ordem de leitura, localização de cada assunto e hierarquia das fontes |
| [Catálogo de diagramas](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/CATALOGO_DIAGRAMAS.md) | Ponto único de acesso a UML, EER e recortes, com classificação e estado |
| [Catálogo de apresentações](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/CATALOGO_APRESENTACOES.md) | M1, M2 e M3, com slides, nós do Figma e notas |
| [Manifesto](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/MANIFESTO_ARTEFATOS.json) | Arquivos do acervo com origem e SHA-256 |
| [Métricas do semestre](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/08-metricas/METRICAS_CONSOLIDADAS_SEMESTRE.md) | Base das seções 10.6 e 23.6–23.10 |
| [Roteiro de Henrique](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/05-roteiros/ROTEIRO_HENRIQUE_M3_FINAL.md) · [storyboard](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/05-roteiros/STORYBOARD_APRESENTACAO_FINAL_M3.md) | Apresentação final consolidada |

## Versões: histórica × candidata à entrega

| Camada | Versão histórica (preservada) | Versão candidata à entrega (Rodadas 4P a 4P.4) |
|---|---|---|
| Requisitos | 30 RF, 3 RNF, 36 US, 125 critérios aprovados | Os mesmos, mais 3 critérios complementares candidatos (CC-01 a CC-03), identificados à parte |
| Regras e permissões | Fontes aprovadas em `docs/02_BUSINESS_RULES/` | RC-01 a RC-07, DC-01 a DC-03 e matriz O-01 a O-29 integradas como candidatas (seções marcadas "Rodada 4P.2") |
| UML | 6 pranchas gerais e 19 artefatos da M2 | Mais MT-01 a MT-04 e SQ-IDEM (`img/uml/m3-4p/`); versões candidatas de CL-02, UC-02, SQ-02, DB-B, CL-G, DB-G e EER-G (`img/uml/m3-4p4/`); AT-G, SQ-G e UC-G sem mudança (omissão didática justificada) |
| Banco | SQL V1, `.mwb` V1 e seis vistas (34/79/50) | V1.1 candidata (MIG-01, 34/81/56): SQL, `.mwb`, extração física e seis vistas sincronizados (0 diferenças), validada em MySQL 8.0.46 e 8.4.11 descartáveis (`arquivos/sql/v1-1-candidata/`, `arquivos/workbench/v1-1-candidata/`, `img/banco/v1-1-candidata/`) |
| Protótipo | `Fluxo Final` (canônico) e versão B | Protótipo candidato (Figma de trabalho, página `8098:3326`), nove jornadas com um ponto de partida cada; 49 exportações em `img/prototipo/candidato-4p4/`; teste humano pendente |
| Apresentação | Versão de 23 slides (Figma, páginas `36:2` e `36:940`) | 24 slides e reserva R01–R31 (páginas `13:2` e `13:3`), 14:20 planejados; roteiro em `acervo/05-roteiros/` |

**Hierarquia de fontes:** (1) baseline histórica preservada; (2) decisões autorizadas; (3) fontes integradas na branch candidata; (4) artefatos da V1.1; (5) aprovações humanas pendentes. Inventário da Rodada 4P.4: [SINCRONIZACAO_ENTREGAVEIS_4P4.md](SINCRONIZACAO_ENTREGAVEIS_4P4.md).

Decisões incorporadas: [DECISOES_E_REGRAS_CANDIDATAS_M3.md](DECISOES_E_REGRAS_CANDIDATAS_M3.md). **Autorização individual do usuário; não é aprovação coletiva, validação da cliente nem homologação docente.**

## Artefatos complementares

| Artefato | Conteúdo | Situação |
|---|---|---|
| [caracteristicas_requisitos.md](caracteristicas_requisitos.md) | Análise documental da qualidade dos 30 RF, 3 RNF e 36 US segundo as oito características; ressalvas Q01–Q09; pendência D8 (priorização e estabilidade) | Documentada (Rodada 3B); análise documental, não homologação |
| [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md) | Procedência e trechos relevantes das Diretrizes GERAIS, do Cronograma e da RFP (cópias arquivadas do AVA) | Documentada (Rodada 4H.1); cópia arquivada pode não refletir o AVA atual |
| [RASTREABILIDADE_GITLAB_M3.md](RASTREABILIDADE_GITLAB_M3.md) | Matriz das 24 issues da M3: quatro dimensões (estado acadêmico, artefato técnico, contribuição individual e validação do revisor), ações de regularização e rascunhos de comentário | Documentada (M3-GITLAB-02; revisada na Rodada 4I); regularização pendente (L25) |
| [portal/](portal/README.md) | Portal HTML autocontido e offline do documento (25 capítulos), com central de diagramas, banco interativo, rastreabilidade, galeria do protótipo e métricas; gerado de `projeto.md` por `portal/build_portal.py` | Rodada 5; candidato, não homologado |
| [AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md) | Auditoria técnica e visual de cada diagrama da entrega candidata (14 campos), achados da auditoria parcial e correções visuais candidatas | Complemento da Rodada 4P.4; candidato, não homologado |
| [AUDITORIA_CONFORMIDADE_DOCUMENTAL_M3.md](AUDITORIA_CONFORMIDADE_DOCUMENTAL_M3.md) | Correspondência entre o modelo de documentação, as exigências do AVA e a documentação atual, com evidência, situação e ação restante; conferência das contagens | Documentada (Rodada 4I); não é homologação |
| [MANIFESTO_ENTREGA_ACADEMICA.md](MANIFESTO_ENTREGA_ACADEMICA.md) | Estrutura do pacote acadêmico (`img/`, `arquivos/`), origem, versão, estado e integridade de cada arquivo; fontes Figma não incorporadas; materiais ausentes | Documentada (Rodada 4K) |
| [DICIONARIO_DE_DADOS_V1.md](DICIONARIO_DE_DADOS_V1.md) | Dicionário físico das 34 tabelas do SQL V1 (colunas, tipos, nulidade, padrões, PK, FK, UNIQUE, CHECK, índices), responsabilidades fora do DDL e divergências com o dicionário preliminar | Documentada (Rodada 4J); gerada do SQL e conferida contra a extração do MySQL |
| [DECISOES_E_REGRAS_CANDIDATAS_M3.md](DECISOES_E_REGRAS_CANDIDATAS_M3.md) | Autorização do usuário (D-01 a D-19), regras candidatas RC-01 a RC-07, critérios candidatos CC-01 a CC-03, matriz de permissões O-01 a O-29 e delta físico MIG-01 proposto | Rodada 4P; candidatas, não integradas às fontes canônicas; não é aprovação coletiva |
| [REVISAO_TECNICA_UML_E_BANCO_M3.md](REVISAO_TECNICA_UML_E_BANCO_M3.md) | Revisão técnica UML (UC-G, CL-G, SQ-G, AT-G, AUD-M2-013), máquinas de estados (fundamentação e especificações preliminares), matriz das 79 FKs, análise das propostas funcionais e especificação do replay idempotente | Revisão técnica dos agentes (Rodadas 4N e 4O); não é homologação |
| [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md) | Rastreabilidade técnica das 36 US: caso, classe, tabela e componente, com a natureza de cada vínculo | Documentada (Rodada 4J); vínculos não aprovados |
| [APRESENTACAO_FINAL_M3_ROTEIRO.md](APRESENTACAO_FINAL_M3_ROTEIRO.md) | Roteiro preliminar de 28/11/2026 (12 slides, cerca de 13 minutos, foco no banco de dados) | **HISTÓRICO**: substituído pela apresentação consolidada e pelo roteiro do acervo (ver abaixo); mantido sem alteração |
| [APRESENTACAO_FINAL_M3.html](APRESENTACAO_FINAL_M3.html) | Primeira versão visual de 28/11/2026 (12 slides em HTML) | **HISTÓRICO**: substituída pela apresentação consolidada; mantida sem alteração |
| Apresentação final consolidada (fora do pacote) | Figma [`Zd6KzeEU816Hubpjvr9nX3`, página `13:2`](https://www.figma.com/design/Zd6KzeEU816Hubpjvr9nX3/?node-id=13-2) (23 slides) e [reserva `13:3`](https://www.figma.com/design/Zd6KzeEU816Hubpjvr9nX3/?node-id=13-3) (15 slides); [exportações, textos e notas](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/01-apresentacoes/m3-final-consolidada/TEXTOS_E_NOTAS.md); [roteiro de Henrique Bonatto](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/05-roteiros/ROTEIRO_HENRIQUE_M3_FINAL.md) (14:10 planejados) | Produzida; validação pendente (L29). O slide da equipe e a ferramenta privada de ensaio não são publicados, porque contêm fotos |

## Controle de pendências e prontidão para entrega

> 🚧 **A documentação final da M3 permanece EM CONSTRUÇÃO** enquanto houver entregáveis obrigatórios incompletos.

- **Controle central:** [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md) registra os 35 IDs L01–L35 (20 abertos e 15 resolvidos com evidência: L01, L09, L10, L12, L13, L14, L16, L18, L19, L20, L22, L23, L24, L28 e L32), com ações, tipos, evidências necessárias, prioridades P0/P1/P2 e checklist de fechamento.
- **"Documentada" ≠ pronta:** no índice acima, "documentada" significa conteúdo redigido a partir de fontes. **Não** significa pronto, homologado ou aprovado.
- **Nenhuma tarefa é dada como concluída sem comprovação.** Informação não encontrada no repositório é tratada como evidência não localizada, não como atividade comprovadamente não realizada.
- **Bloqueadores de entregáveis obrigatórios (P0):**
  - calendário definitivo (L02); a rubrica foi conferida (L01 resolvida);
  - avaliação da cliente (L08, L31);
  - validação da apresentação final consolidada (L29): ensaio, teste em projetor, aprendizados reais e aprovação da equipe;
  - autoavaliação/avaliação 360° coletiva (L30);
  - versionamento da RFP, já localizada, e dados da cliente (L06, L07);
  - regularização acadêmica das issues no GitLab e esclarecimento sobre a criação concentrada (L25, risco de conformidade).
- **Outros pontos relevantes:** fechamentos nativos para Lead Time e Cycle Time (L26); priorização e estabilidade dos requisitos (L10); versão definitiva do protótipo (L17).
- **Nenhuma dessas pendências impede preparar o material.** A homologação ou nota do professor (L03) não é pré-condição para preparar o que será apresentado a ele.
- **Placeholders:** os pontos onde falta informação estão marcados com `🚧 EM CONSTRUÇÃO — PENDÊNCIA LXX`, neste README, no início do [`projeto.md`](projeto.md) e nos capítulos 6–11, 14–17, 21–23 e 25.

## Itens fora do `projeto.md` (pendentes)

Entregáveis obrigatórios **incompletos ou não localizados** entre os arquivos versionados e consultados. Isso não comprova que não existam fora do repositório; a equipe deve apresentar a evidência ou providenciá-los.

**Apresentação final da M3**

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIAS L29, L04**
>
> **Situação (Rodada 4M):** a apresentação consolidada foi **construída** no Figma (página `13:2`, 23 slides; reserva `13:3`, 15 slides), na identidade visual da M2 e da M3, com 14:10 planejados, Henrique Bonatto como apresentador único, [roteiro integral](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/05-roteiros/ROTEIRO_HENRIQUE_M3_FINAL.md), métricas do semestre e demonstração com plano B. O roteiro e o HTML de 12 slides desta pasta são históricos.
>
> **Insumo necessário:** ensaio cronometrado, teste em projetor, aprendizados reais da equipe (slide 22), decisão da versão do protótipo usada na demonstração (L17) e aprovação da equipe.
>
> **Limitações registradas:** duração não comprovada; navegação do protótipo conferida só estruturalmente; ferramenta privada de ensaio com responsividade limitada em celulares; apresentação não homologada.
>
> **Critério de conclusão:** ensaio dentro de 10–15 minutos, teste em projetor, aprendizados incorporados e aprovação da equipe registrados.
>
> **Controle:** [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).

**Autoavaliação/avaliação 360° coletiva**

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIA L30**
>
> **Insumo necessário:** autoavaliação/avaliação 360° **coletiva** da M3, refletindo aprendizagem com o processo, dificuldades encontradas e participação de cada membro (Diretrizes GERAIS §9, R67).
>
> **Providência:** a equipe preenche e vincula a avaliação. Nenhum texto é redigido em nome da equipe.
>
> **Critério de conclusão:** avaliação 360° coletiva vinculada.
>
> **Controle:** [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).

**Avaliação da cliente**

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIAS L08, L31**
>
> **Insumo necessário:** registro da avaliação da cliente Giulia.
>
> **Providência:** não foi localizada evidência verificável da avaliação da cliente nas fontes consultadas. A equipe deve informar se a avaliação já ocorreu e apresentar o registro, ou providenciar sua realização.
>
> **Critério de conclusão:** registro real, com data e autoria, vinculado.
>
> **Controle:** [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).

**Materiais editáveis e imagens**

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIA L32**
>
> **Situação:** `img/` e `arquivos/` foram criados na Rodada 4K, com 66 arquivos: protótipo, Site Map, pranchas UML gerais e da M2, exportações do Workbench, SQL e `.mwb` ([MANIFESTO_ENTREGA_ACADEMICA.md](MANIFESTO_ENTREGA_ACADEMICA.md)).
>
> **Insumo necessário:** decisão sobre o formato editável de entrega (D6).
>
> **Providência:** decidir o formato e versionar as exportações.
>
> **Critério de conclusão:** arquivos versionados no formato decidido.
>
> **Controle:** [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).

**Licença**

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIA L33**
>
> **Insumo necessário:** decisão da equipe sobre a licença, os titulares e o ano. Não há `LICENSE`, e a licença MIT do modelo DoaÍ não se aplica a este projeto (D10).
>
> **Providência:** registrar a decisão.
>
> **Critério de conclusão:** decisão registrada; `LICENSE` criado só depois dela, se for o caso.
>
> **Controle:** [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).

## Situação acadêmica

- Não foi localizada, nas fontes consultadas, comprovação de homologação acadêmica, e ela não é presumida (L03).
- O "aceite documental do solicitante" de 27/10/2026 e o encerramento operacional da M2 de 09/11/2026 (PR #137, não mesclado) são registros internos da equipe, **não** nota nem parecer do professor.
- Não foi localizada evidência verificável da avaliação da cliente (L08).
- Datas conferidas no cronograma (R68, [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md)): Monitoria 3 em 01/12/2026, Milestone 3 (Final) em 08/12/2026 e Avaliação da Fábrica em 15/12/2026. A própria fonte declara o calendário **não definitivo** (L02).

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIAS L02, L03**
>
> **Insumo necessário:** confirmação do calendário definitivo e, quando existir, registro oficial de parecer ou nota do professor.
>
> **Providência:** confirmar o calendário no AVA e vincular o registro oficial.
>
> **Critério de conclusão:** calendário definitivo confirmado; registro vinculado.
>
> **Controle:** [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).
