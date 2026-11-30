# Auditoria de conformidade documental — M3

**Projeto:** Rede de Apoio a Cuidadores de Idosos · **Disciplina:** Fábrica de Software I — IFRO · **Entrega:** Milestone 3 (Final), 2026
**Rodada:** 4I, atualizada na 4M · **Data:** 2026-11-28; atualização em 2026-11-29 · **Base:** branch `docs/m3-documentacao-base-20261128` (PR #140, Draft)

> 🚧 **Esta auditoria não é homologação.** Ela confronta a documentação com o modelo de documentação da equipe e com as fontes do AVA em cópia arquivada. "Atendida com evidência" significa que o conteúdo exigido existe e tem fonte; **não** significa avaliação, nota ou aprovação do professor ou da cliente, que não foram localizadas (L03, L08). Controle das pendências: [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).

## 1. Fontes da conferência

| Fonte | O que define | Ressalva |
|---|---|---|
| Modelo de documentação fornecido pela equipe (DoaÍ) | Estrutura: `README.md`, `projeto.md`, `caracteristicas_requisitos.md`, `LICENSE` (MIT de outros autores), imagens e arquivos editáveis | Não versionado neste repositório; descrito no planejamento do [PR #139](https://github.com/webkauadev/rede-de-apoio/blob/2936b8b347e3aa99403e2e6181840d9692e4eed1/docs/08_MILESTONE/M3_2026/ARQUITETURA_DA_DOCUMENTACAO_FINAL.md). Só a organização é seguida; conteúdo, autores e licença do modelo não são copiados. |
| Diretrizes GERAIS (R67) | Rubrica da M3, apresentação, autoavaliação, GitLab, Kanban e métricas | Cópia arquivada ([FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md)) |
| Cronograma (R68) e RFP (R69) | Datas e contexto do produto | Calendário declarado não definitivo pela própria fonte |
| Oficina de Kanban no GitLab (R70) | Definições operacionais das métricas | Material da disciplina na mesma cópia arquivada |

**Diretrizes específicas da FS I:** as Diretrizes GERAIS citam o documento "Diretrizes de Trabalho em Equipe – Fábrica de Software I" e dizem que, sem indicação específica, prevalece o padrão geral (R67). A pasta arquivada tem 11 arquivos (Diretrizes GERAIS, Cronograma, sete RFPs e dois `.zip`); nenhum é a diretriz específica da FS I. Vale, portanto, o padrão geral.

## 2. Correspondência com o modelo de documentação

| # | Exigência do modelo | Onde está | Situação | Ação restante |
|---|---|---|---|---|
| 1 | README de apresentação | [README.md](README.md) | Atendida com evidência | — |
| 2 | Identificação completa da equipe | [README, Equipe](README.md#equipe) | **Parcial:** nomes de exibição e usuários do GitLab institucional | Cada integrante confirma o nome completo (L35) |
| 3 | Resumo do projeto | [Capítulo 1](projeto.md#1-resumo-do-projeto) | Atendida com evidência | — |
| 4 | Stakeholders | [Capítulo 6](projeto.md#6-usuários-papéis-e-stakeholders) | **Parcial:** papéis e cliente Giulia; demais stakeholders ausentes | Dados autorizados da cliente (L07) |
| 5 | Introdução | [Capítulo 2](projeto.md#2-introdução) | Atendida com evidência | — |
| 6 | Concepção do sistema | [Capítulo 4](projeto.md#4-concepção-do-sistema) | Atendida com evidência | — |
| 7 | Descrição geral | [Capítulo 5](projeto.md#5-descrição-geral) | Atendida com evidência | — |
| 8 | Sistemas similares | [Capítulo 7](projeto.md#7-abrangência-e-sistemas-similares) | **Parcial:** 3 sistemas com fonte oficial | Validação da equipe (L15-A) |
| 9 | Suposições e dependências | [Capítulo 8](projeto.md#8-suposições-e-dependências) | **Parcial:** faltam as suposições de negócio | L15-C |
| 10 | Estudo de viabilidade | [Capítulo 9](projeto.md#9-estudo-de-viabilidade) | **Parcial:** econômica sem dados | L15-B |
| 11 | Metodologia | [Capítulo 10](projeto.md#10-metodologia-kanban) | **Parcial:** dados reais do GitLab documentados | Regularização das issues (L25) |
| 12 | Requisitos funcionais e não funcionais | [Capítulos 11](projeto.md#11-requisitos-funcionais)–[12](projeto.md#12-requisitos-não-funcionais); [caracteristicas_requisitos.md](caracteristicas_requisitos.md) | Atendida com evidência (transcrição fiel e análise de qualidade) | Decisões das ressalvas e validação com a cliente (L09–L11) |
| 13 | User Stories | [Capítulo 13](projeto.md#13-user-stories) | Atendida com evidência (36 US, 125 critérios aprovados) | — |
| 14 | Prototipagem | [Capítulos 14](projeto.md#14-prototipagem)–[15](projeto.md#15-fluxos-do-protótipo) | **Parcial:** snapshot conferido com o Figma atual (seção 14.7); versão definitiva e divergências dependem da equipe (L17) | L16, L17 |
| 15 | DER e dump SQL | [Capítulo 16](projeto.md#16-modelo-lógico-e-físico-do-banco-de-dados); [`entrega/sql-eer/`](https://github.com/webkauadev/rede-de-apoio/tree/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer) | **Parcial:** DDL completo validado (34 tabelas, 79 FKs) e EER nativo com seis diagramas; o SQL é estrutural, sem dados | Dicionário físico das 34 tabelas em [DICIONARIO_DE_DADOS_V1.md](DICIONARIO_DE_DADOS_V1.md); decisões sobre o dicionário preliminar e o PR #126 (L22); revisão de cardinalidades (L23) |
| 16 | Diagramas UML | [Capítulos 17](projeto.md#17-diagramas-de-atividades)–[20](projeto.md#20-diagramas-de-casos-de-uso) | **Parcial:** 6 pranchas gerais e 19 diagramas da M2 exportados no estado atual (`img/uml/`); máquina de estados e revisões pendentes | L19, L20 |
| 17 | Especificação dos casos de uso | [Capítulo 21](projeto.md#21-especificação-dos-casos-de-uso) | Atendida com evidência (32 de 32 casos) | Decisões das lacunas (L12, L13) |
| 18 | Rastreabilidade | [Capítulo 22](projeto.md#22-matrizes-de-rastreabilidade); [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md) | **Parcial:** cadeia consolidada com fonte (documentada, por grupo e analítica); vínculos não aprovados | Aprovação da equipe (L24, L28) |
| 19 | Referências | [Capítulo 25](projeto.md#25-referências) | **Parcial:** 73 referências conferidas | Material de aula e padrão bibliográfico (L05) |
| 20 | Imagens | [`img/`](img/): protótipo (snapshot), Site Map, UML e EER; [MANIFESTO_ENTREGA_ACADEMICA.md](MANIFESTO_ENTREGA_ACADEMICA.md) | **Parcial:** protótipo ainda é o snapshot de 09/10/2026 | Conferência do Figma atual (L16) |
| 21 | Arquivos editáveis | [`arquivos/`](arquivos/): SQL e `.mwb` (cópias íntegras); Figma por link | **Parcial** | Decisão D6 (L32) |
| 22 | Licenciamento (MIT no modelo) | Não há `LICENSE` | **Não atendida:** o MIT do modelo pertence a outros autores | Decisão da equipe; `LICENSE` só depois dela (L33) |

## 3. Exigências do AVA

| Exigência | Fonte | Evidência | Situação | Ação restante |
|---|---|---|---|---|
| Rubrica da M3 (100 pontos) | R67 §9.1 | [FONTES §1.1](FONTES_ACADEMICAS_AVA_M3.md#11-pontuação-da-m3--fs-i-r67-91) | Conferida (L01 resolvida) | — |
| Documentação do Projeto (40) | R67 §9.1 | Seção 2 desta auditoria | Parcial | Pendências da seção 2 |
| Diagramas UML (20) | R67 §9.1 | Capítulos 17–21 | Atendida tecnicamente (Rodada 4P), sem homologação | L05; leitura em projetor (L29) |
| Modelagem do Banco de Dados (10) | R67 §9.1 | Capítulo 16 | Atendida tecnicamente (Rodada 4P), sem homologação | Leitura em projetor (L29); MIG-01 proposto |
| Processos (5): GitLab obrigatório e contribuição individual | R67 §4, §5, §7, §9; R69 §7 | [Capítulo 10](projeto.md#10-metodologia-kanban) (seção 10.6, semestre); [RASTREABILIDADE_GITLAB_M3.md](RASTREABILIDADE_GITLAB_M3.md) | **Parcial, com risco:** 190 issues no semestre; autoria distribuída na M1 e concentrada numa conta na M2 e na M3, com movimentação distribuída; nenhum comentário de usuário; nenhum fechamento definitivo | Regularização e esclarecimento com o professor (L25) |
| Métricas Cycle Time, Lead Time, Throughput e WIP | R67 §2; R70 §5 | [Capítulo 23](projeto.md#23-processos-e-métricas), seções 23.6–23.10 (semestre, 29/11/2026) | **Parcial:** Throughput por fechamentos definitivos = 0 e WIP (máximo 5, médio 0,90, atual 1) calculados; indicadores auxiliares com denominadores; Lead Time e Cycle Time oficiais indisponíveis sem fechamento definitivo | Fechamentos nativos definitivos após a validação (L26) |
| Fluxo mínimo do board | R67 §6 | Capítulo 10 | Atendida com evidência: labels Backlog, Opened, Doing e Closed em uso | — |
| Apresentação (15): banco de dados, 10–15 min, produto, equipe, métricas, dificuldades e aprendizagem | R67 §8, §8.3 | Apresentação consolidada no Figma (`Zd6KzeEU816Hubpjvr9nX3`, página `13:2`; 23 slides + 15 de reserva; 14:10 planejados); [roteiro integral](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/05-roteiros/ROTEIRO_HENRIQUE_M3_FINAL.md); [slides e notas](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/01-apresentacoes/m3-final-consolidada/TEXTOS_E_NOTAS.md) | **Produzida; validação pendente:** sem ensaio, sem teste em projetor, aprendizados reais ausentes, sem aprovação da equipe | Ensaio, projetor, aprendizados e aprovação (L29) |
| Autoavaliação 360° coletiva (5) | R67 §9 | Não localizada | **Não atendida** | A equipe preenche (L30) |
| Nota do Cliente (5) | R67 §9.1 | Não localizada | **Não atendida** | Avaliação da cliente (L08, L31) |
| Calendário | R68 | Datas de 01/12, 08/12 e 15/12/2026 | Pendente de confirmação | L02 |
| Correções obrigatórias da monitoria | R67 §3 | Monitoria 3 prevista para 01/12/2026 | Acompanhamento | Registrar as correções apontadas |

**Divergência entre fontes do AVA:** a oficina diz que "as métricas valem 20 pontos no Milestone 1 e 15 nos milestones 2 e 3" (R70), mas a rubrica da M3 da FS I atribui 5 pontos a Processos (R67 §9.1). A documentação segue R67, que reflete os templates cadastrados no FSQA. Incluir a dúvida na consulta ao professor prevista na L25.

## 4. Conferência das contagens (Rodada 4I)

| Item | Esperado | Conferido | Método |
|---|---:|---:|---|
| Capítulos do `projeto.md` | 25 | 25 | Cabeçalhos `## 1.` a `## 25.` em sequência |
| Requisitos funcionais | 30 | 30 | IDs distintos no capítulo 11 |
| Requisitos não funcionais | 3 | 3 | IDs distintos no capítulo 12 |
| User Stories | 36 | 36 | Blocos `#### US-xxx` no capítulo 13 |
| Critérios de aceite aprovados | 125 | 125 | Itens numerados após "Critérios de aceite aprovados" |
| Casos de uso especificados | 32 | 32 | Blocos `#### U-xx` no capítulo 21 |
| Issues da M3 no GitLab | 24 | 24 | #255–#278 únicas na matriz |
| Pendências | 35 | 35 | L01–L35: 20 abertas e 15 resolvidas com evidência (Rodadas 4P e 4P.1; antes, depois e evidência em PENDENCIAS, seções H.3 e H.4) |
| Issues do semestre no GitLab | 190 | 190 | Coleta consolidada de 29/11/2026 (M1 70, M2 96, M3 24) |
| Arquivos do pacote (`img/`, `arquivos/`) | — | 85 | Manifesto × arquivos e `SHA256SUMS` conferidos por script |
| Tabelas no dicionário físico | 34 | 34 | Script sobre o SQL; FKs, CHECKs e índices conferidos contra `estrutura_fisica.json` |
| PK / FK / CHECK / UNIQUE secundárias | 34 / 79 / 50 / 44 | 34 / 79 / 50 / 44 | Idem |
| US na matriz técnica | 36 | 36 | IDs do índice canônico |
| Links internos e âncoras | — | 0 quebrados | Verificação automática nos `.md` da entrega |
| Links locais em cópia isolada do pacote | — | 844 funcionando; 0 para fora do pacote | Cópia fora do repositório (Rodada 4L); 264 permalinks fixados em `51bb001` para fontes canônicas |

## 5. Correções feitas nesta rodada

- **README:** resumo dos capítulos (11 documentadas, 14 parcialmente documentadas, 0 sem redação); rubrica dada como conferida; situação da apresentação e das métricas atualizada; histórico das rodadas com 4H.2, M3-GITLAB-01/02 e 4I; placeholder de identificação da equipe.
- **Capítulo 7:** a comparação confronta comportamento especificado com produtos em operação; nenhuma implementação é demonstrada.
- **Capítulo 9:** o bloqueio e a auditoria de acessos negados (US-035) passam a ser descritos como comportamento especificado.
- **Capítulo 10:** labels obrigatórias e colunas fixas do board (R67 §6 e §6.1; R70).
- **Capítulo 16:** aviso condicionado à rubrica ajustado, porque a rubrica já foi conferida; conferência do dicionário contra o SQL por nome de tabela (L22 parcial).
- **Capítulo 21:** avisos de "domínios pendentes" e "parte 2" substituídos por referências às seções 21.7–21.9; nota de que as lacunas da 21.5 antecedem a especificação.
- **Capítulo 22:** limitação histórica da 22.6 remetida às seções 22.7–22.9.
- **Capítulo 23:** definições operacionais com fonte (R67, R70); WIP separado em três recortes (momento da coleta, fim de dia e intradiário); Throughput semanal.
- **Capítulo 24 e pendências:** L27 e L29 atualizadas; L35 aberta; nova classificação por natureza.
- **Capítulo 25:** R70 incluída.
- **Matriz GitLab:** quatro dimensões independentes para as 24 issues.

## 5.3 Correções da Rodada 4L

- Links: 352 links que saíam do pacote foram trocados por cópias internas (88) ou por permalinks fixados em `main` @ `51bb001` com o mesmo caminho e âncora (264). Teste em cópia isolada sem falhas. A apresentação HTML e o roteiro não foram alterados.
- Protótipo: 26 frames conferidos pixel a pixel com o Figma atual (L16 resolvida); três versões coexistentes registradas na seção 14.7; 15 versões atuais e 4 variantes corrigidas exportadas por leitura.
- Natureza dos artefatos visuais (conceitual, lógico, físico, UML, prancha, evidência) registrada na seção 17.1.
- Controle de pendências reorganizado por natureza; preparar a entrega não depende de homologação do professor.

## 5.2 Correções da Rodada 4K

- Pacote acadêmico organizado: `img/` e `arquivos/` com 66 arquivos (40 cópias com SHA-256 idêntico e 26 exportações de leitura do Figma), `SHA256SUMS` e [MANIFESTO_ENTREGA_ACADEMICA.md](MANIFESTO_ENTREGA_ACADEMICA.md).
- L18 resolvida (exportações atuais da UML); L32 avançou (falta a decisão D6).
- O Site Map de `ES-03/` pertence a outro projeto e **não** foi incorporado; o Site Map do projeto foi exportado do Figma (`5003:42`).
- Rascunho CL-03 e laboratório de navegação registrados e não incorporados.
- Cobertura padronizada como "caso de uso ou nota sistêmica".

## 5.1 Correções da Rodada 4J

- [DICIONARIO_DE_DADOS_V1.md](DICIONARIO_DE_DADOS_V1.md): dicionário físico das 34 tabelas, gerado do SQL e conferido contra a extração do MySQL; divergências do dicionário preliminar registradas.
- [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md): rastreabilidade técnica das 36 US, reaproveitando o PR #126 depois de conferi-lo contra as fontes vigentes.
- Seções 22.7.1 e 22.9 corrigidas: os vínculos caso → classe (por grupo) e classe → tabela estão documentados na especificação UML da M2.
- R59 corrigida (GitLab consultado); R71–R73 incluídas; nomes de exibição do GitLab registrados no README (L35 parcial).
- O material "UML — Modelagem do Sistema" em HTML não foi localizado no repositório nem na cópia arquivada do AVA. O inventário de materiais registra só uma captura PNG dessa página, mantida fora do Git; a L05 continua aberta.

## 5.4 Correções da Rodada 4M

- Capítulo 10: seção 10.6 com o processo do semestre (três milestones, 190 issues, autoria × atribuição × movimentação, ponto de conformidade sobre a criação concentrada, GitHub × GitLab, atualização das #274 e #275).
- Capítulo 23: seções 23.6–23.10 com a coleta consolidada de 29/11/2026. A coleta de 28/11 foi preservada como registro histórico. Inclui fechamento revertido da #34, convenção operacional de reabertura, denominadores, Throughput semanal pelo quadro, WIP e divergência da M2 por fuso.
- Capítulo 24 e PENDENCIAS: L04, L25, L26 e L29 atualizadas; classificação operacional A–G; pauta do comitê e da Monitoria 3; delimitação das próximas rodadas técnicas.
- README e manifesto: apresentação consolidada e acervo central vinculados por permalink; roteiro e HTML de 12 slides marcados como históricos.
- Nenhuma pendência foi encerrada nesta rodada.

## 5.14 Documentação acadêmica interativa (Rodada 5)

- **Portal:** HTML autocontido em [`portal/`](portal/README.md), com os 25 capítulos derivados de `projeto.md`, sem segunda versão textual.
- **Verificações:** as contagens e a semântica (banco 34/310/81/56/156; rastreabilidade 30/3/36/125/3; multiplicidades do CL-G reconstruído) são conferidas automaticamente na geração.
- **`projeto.md`:** passou a exibir os diagramas candidatos corrigidos como imagem principal, com os originais como evidência histórica.
- **Natureza:** o portal não é homologação.

## 5.13 Auditoria individual dos diagramas (complemento da Rodada 4P.4)

- **Escopo:** auditoria técnica e visual de todos os diagramas da entrega candidata, com os 14 campos por diagrama, em [AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md).
- **Achados corrigidos:** os 7 achados da auditoria parcial.
- **Novos candidatos:** dez versões candidatas de correção visual para defeitos dos originais protegidos.
- **Evidência:** inspeção visual e geométrica. Validador e checksums não são evidência de qualidade.

## 5.12 Correções da Rodada 4P.4

- **Propagação:** inventário de todos os artefatos afetados desde a 4P, com classificação e correção ([SINCRONIZACAO_ENTREGAVEIS_4P4.md](SINCRONIZACAO_ENTREGAVEIS_4P4.md)).
- **UML e relacional:** versões candidatas de CL-02, UC-02, SQ-02, DB-B, CL-G, DB-G e EER-G no Figma de trabalho (página `8117:3326`), exportadas em PNG e SVG; originais preservados; AT-G, SQ-G e UC-G com omissão didática justificada.
- **Protótipo e arquitetura da informação:** 49 exportações das telas base e dos estados das nove jornadas; pontos de partida corrigidos (nove, um por jornada); registros candidatos em `SCREEN_REGISTRY.yaml`, `STATE_MATRIX.yaml` e `FIGMA_REGISTRY.yaml`, sem alterar os blocos canônicos verificados pelo validador.
- **Rastreabilidade:** situação atual dos achados tela × atributo (MATRIZ, seção 9.4) e cadeia das fontes candidatas (MATRIZ, seção 10; `projeto.md`, seção 22.12).
- **Apresentação, roteiro e ensaio:** 24 slides, reserva R01–R31, notas e roteiro sincronizados (14:20 planejados); versão anterior preservada; HTML privado regenerado fora do repositório.
- **Pendências:** 35 IDs reavaliados (PENDENCIAS, H.7); nenhum encerrado.

## 5.11 Correções da Rodada 4P.3

- **Workbench V1.1:** produzido pelo procedimento nativo, em Xvfb isolado e sem sudo; o bloqueio da 4P.2 foi resolvido.
- **Correspondência com o SQL:** 0 diferenças em colunas, índices e FKs; 81/81 cardinalidades corretas. Os CHECKs são verificados só no SQL.
- **Layout:** preservado nas seis vistas, com seis exportações novas em `img/banco/v1-1-candidata/`.
- **MIG-01:** revalidada em MySQL 8.0.46 e 8.4.11, com estrutura efetiva idêntica entre migração e importação do zero. A precondição das CANCELADAS anteriores foi documentada e testada.
- **Integração documental:** as referências que descreviam as regras como "não integradas" foram harmonizadas: elas estão integradas na branch, sem aprovação coletiva.
- **Congelamento técnico:** registrado em PENDENCIAS H.6. A V1 histórica foi preservada e nenhuma pendência foi encerrada.

## 5.10 Correções da Rodada 4P.2

- **Integração rastreável na branch:** regras candidatas, matriz, critérios complementares (bloco separado), fluxos de U-16 e U-17, contrato de concorrência, catálogo de estados e referências UML, sem alterar a baseline.
- **MIG-01:** produzida e validada em MySQL 8.0.46 descartável (V1.1: 34/81/56; 20/20 + 2/2). Workbench V1.1 bloqueado por ausência de display isolado; V1 preservada.
- **SQ-IDEM:** C1 cobre tarefa CANCELADA com versão válida.
- **Protótipo:** jornada da Pessoa Idosa incorporada, sem rotas de escrita, e referência única por jornada.
- **Documentação:** capítulos 13 (§13.3), 15 (§15.7.2), 16 (§16.6), 18 e 24; dicionário (anexo V1.1); manifesto; checksums (99 arquivos); pauta da monitoria e mudanças necessárias na apresentação identificadas (PENDENCIAS G.5 e G.6). Nenhuma pendência encerrada.

## 5.9 Correções da Rodada 4P.1

- **Decisões:** DC-01 a DC-03 autorizadas pelo usuário e registradas como regras candidatas (DECISOES §2.1). A invalidação temporal tem garantia lógica imediata e efetivação física proposta (varredura agendada e primeira operação). Matriz sem pendência sensível. MIG-01 revisada para quatro motivos, com origem e autores (proposta, não implementada).
- **Diagramas:** notação inicial corrigida nas quatro máquinas; MT-01 TR-5 em linha contínua com gatilho temporal; MT-03 com DC-01; SQ-IDEM com BEGIN, reserva atômica, ROLLBACK nos ramos rejeitados e COMMIT. Reexportados com checksums.
- **Protótipo:** regressões da 4P recuperadas na página `8098:3326`: 150 frames do fecho de navegação da versão B, 35 rotas restauradas, N01 no aceite, fluxos do PR #137 reconstruídos (E07-409, E16-H, E16-Co, E16-V, E16-N) e correções da 4P reaplicadas em 60 frames. Teste de regressão estrutural com 984/984 arestas preservadas; navegação ao vivo não executada; checklist humano preparado.
- **Pendências:** L13 encerrada; 15 resolvidas e 20 abertas; 35 IDs preservados.

## 5.8 Correções da Rodada 4P

- **Decisões e regras:** novo `DECISOES_E_REGRAS_CANDIDATAS_M3.md`, com a autorização do usuário (sem aprovação coletiva), D-01 a D-19, DC-01 a DC-03, RC-01 a RC-07, CC-01 a CC-03 (baseline de 125 critérios mantida), matriz O-01 a O-29 e MIG-01 (proposta; SQL e `.mwb` inalterados).
- **Diagramas:** MT-01 a MT-04 e SQ-IDEM produzidos no Figma de trabalho (página `8092:3326`), conforme a revisão técnica §14, e exportados em PNG e SVG (`img/uml/m3-4p/`, com SHA-256).
- **Protótipo:** protótipo candidato na página `8098:3326`, cópia isolada da versão B, com correções R4O-01 a R4O-10 e rotas verificadas estruturalmente (93 rotas, 0 destino quebrado); navegação ao vivo não executada; originais preservados.
- **Documentação:** capítulos 11, 15, 16, 17, 18, 21, 22 e 24, `caracteristicas_requisitos.md` §7.3 e §8.1, matriz técnica, dicionário, manifesto, README, acervo (catálogo, índice e manifesto) e PENDENCIAS (B, C, D, E, G e H.3).
- **Pendências:** 10 encerradas com evidência (L09, L10, L12, L19, L20, L22, L23, L24, L28, L32); 35 IDs preservados.

## 5.7 Correções da Rodada 4O

- Matriz tela → atributo das 17 telas em `MATRIZ_RASTREABILIDADE_TECNICA.md`, seção 9 (R4N-08 resolvido tecnicamente), com a correspondência inversa classes × telas e sequências.
- Linguagem de cobertura corrigida: 31 US com caso de uso e 5 só com nota sistêmica (matriz técnica, capítulo 22, revisão técnica).
- Revisão técnica, seções 8–13: especificações preliminares das máquinas de estados, análise das três propostas funcionais do ChatGPT (não aprovadas), especificação preliminar do replay idempotente e achados R4O-01 a R4O-14.
- PENDENCIAS: pauta G reorganizada em perguntas numeradas (D-01 a D-19 para a equipe, P-01 a P-10 para o professor, C-01 a C-03 para a cliente), lista curta para a Monitoria 3 e seção H.2.
- Nenhuma pendência foi encerrada; nenhum requisito, regra, SQL, Workbench, Figma ou protótipo foi alterado.

## 5.6 Correções da Rodada 4N

- Novo [REVISAO_TECNICA_UML_E_BANCO_M3.md](REVISAO_TECNICA_UML_E_BANCO_M3.md): revisão técnica das pranchas UML (L20), fundamentação das máquinas de estados (L19), confronto das orientações da aula com o resumo (L05, parcial) e matriz das 79 FKs (L23: 44 conformes, 35 omissões didáticas justificadas, 0 divergência).
- Capítulos 16, 17 e 24, README e PENDENCIAS atualizados com remissões ao relatório; achados R4N-01 a R4N-09 registrados como propostas, sem alterar requisitos, regras, diagramas, protótipo, SQL nem Workbench.
- Métricas consolidadas do acervo: a frase "nenhum fechamento nativo" da seção 7 foi corrigida para "nenhum fechamento definitivo" (fechamento revertido da #34); o manifesto do acervo foi atualizado (checksum).
- Nenhuma pendência foi encerrada nesta rodada.

## 5.5 Situação por critério da rubrica (Rodada 4M)

Sem notas: a tabela distingue o que foi produzido, a evidência disponível, o nível de conformidade, o que depende de validação e o que está ausente.

| Critério (peso) | Conteúdo produzido | Evidência disponível | Conformidade | Validação pendente | Entregável ausente |
|---|---|---|---|---|---|
| Documentação do Projeto (40) | 25 capítulos redigidos (11 documentados e 14 parciais); requisitos, US, casos de uso, dicionário e rastreabilidade com fonte | `projeto.md`, `caracteristicas_requisitos.md`, dicionário, matriz técnica e pacote `img/` e `arquivos/` | Parcial | Decisões da equipe (L09–L13, L15, L17, L22, L24), dados da cliente (L07, L11), identificação (L35) | `LICENSE` (L33, depende de decisão) |
| Diagramas UML (20) | 6 pranchas gerais, 19 artefatos da M2 e 5 pranchas da Rodada 4P (MT-01 a MT-04, SQ-IDEM), exportados no estado atual | `img/uml/`; capítulos 17–21; [catálogo de diagramas](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/CATALOGO_DIAGRAMAS.md) | Atendida tecnicamente, sem homologação | Fonte da aula (L05); leitura em projetor (L29); integração coletiva das regras candidatas | — |
| Apresentação (15) | Apresentação consolidada: 23 slides, 15 de reserva, 14:10 planejados, roteiro integral, demonstração com plano B | Figma `13:2` e `13:3`; [slides e notas](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/01-apresentacoes/m3-final-consolidada/TEXTOS_E_NOTAS.md); roteiro no acervo | Produzida, não validada | Ensaio, projetor, aprendizados reais, versão do protótipo (L17), aprovação (L29) | — |
| Modelagem do Banco de Dados (10) | SQL de 34 tabelas validado em MySQL 8.4.11, `.mwb` com 6 diagramas, dicionário físico | `arquivos/`, `img/banco/`, capítulo 16, dicionário | Atendida tecnicamente, sem homologação | Leitura em projetor (L29); delta MIG-01 só proposto | — |
| Processos (5) | Kanban no GitLab nas três milestones; métricas do semestre | Capítulos 10 e 23; [métricas consolidadas](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/08-metricas/METRICAS_CONSOLIDADAS_SEMESTRE.md) | Parcial, com risco | Regularização e esclarecimento (L25); fechamentos definitivos (L26) | — |
| Auto-avaliação (5) | — | Não localizada | Não atendida | — | Avaliação 360° coletiva (L30) |
| Nota do Cliente (5) | — | Não localizada | Não atendida | — | Avaliação da cliente (L08, L31) |

## 6. Veredito

A documentação está **estruturalmente completa e rastreável**, mas **não está pronta para a entrega definitiva**:

- os 25 capítulos têm redação, e os conteúdos centrais (requisitos, User Stories, casos de uso e banco) estão transcritos ou especificados com fonte;
- três itens da rubrica que somam 25 pontos dependem de trabalho fora da documentação: a validação da apresentação já construída (15; ensaio, projetor, aprendizados e aprovação), a autoavaliação 360° coletiva (5) e a nota da cliente (5);
- o critério Processos tem risco de conformidade: criação concentrada das issues na M2 e na M3, nenhum comentário de usuário e nenhum fechamento definitivo no semestre (seções 10.6 e 23.7);
- não há homologação acadêmica nem avaliação da cliente registradas.
