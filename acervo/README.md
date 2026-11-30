# Acervo do projeto — Rede de Apoio a Cuidadores de Idosos

> **O que é:** acervo técnico **auxiliar** que reúne, organiza e aponta para os artefatos já produzidos no projeto (Fábrica de Software I — IFRO). Criado em 2026-11-29 (missão ACERVO-01) na branch `docs/m3-documentacao-base-20261128` (PR #140, Draft), sobre a baseline congelada `9fb41a1`.
> **O que não é:** não substitui as fontes canônicas, não altera a hierarquia entre elas e não substitui a pasta de entrega acadêmica congelada [`entrega/m3-final-2026/`](../entrega/m3-final-2026/README.md). Nenhum arquivo original foi movido, apagado ou alterado.
> **Princípio:** recuperar → inventariar → organizar → versionar. Quando um material já estava versionado, o acervo usa um link para ele em vez de copiar o binário.

## Por onde começar

| Quero… | Abra |
|---|---|
| Encontrar qualquer diagrama (UML, banco, recortes) | [CATALOGO_DIAGRAMAS.md](CATALOGO_DIAGRAMAS.md) |
| Ver as apresentações da M1, M2 e M3, com slides e notas | [CATALOGO_APRESENTACOES.md](CATALOGO_APRESENTACOES.md) |
| Recuperar o contexto do projeto (agentes de IA e novos integrantes) | [INDICE_PARA_AGENTES.md](INDICE_PARA_AGENTES.md) |
| Conferir arquivos, origem e SHA-256 | [MANIFESTO_ARTEFATOS.json](MANIFESTO_ARTEFATOS.json) |

## Estrutura

| Pasta | Conteúdo |
|---|---|
| [01-apresentacoes/](01-apresentacoes/README.md) | PNG e textos/notas da M3 (principal e reserva) e das duas apresentações da M2 |
| [02-diagramas-uml/](02-diagramas-uml/README.md) | Rascunho do CL-03; índice dos diagramas UML já versionados |
| [03-banco-de-dados/](03-banco-de-dados/README.md) | Índice do SQL, `.mwb`, diagramas, dicionário, testes e relatórios (sem cópias) |
| [04-prototipo/](04-prototipo/README.md) | Laboratório de navegação E06/E07/E16; índice das telas, estados e capturas |
| [05-roteiros/](05-roteiros/README.md) | Decisão sobre o apresentador da M3, rascunho de fala e índice dos roteiros |
| [06-fontes-academicas/](06-fontes-academicas/README.md) | Referências do AVA (sem cópias) |
| [07-historico/](07-historico/README.md) | CL-03 original arquivado; índice das fontes históricas e PRs |
| [08-metricas/](08-metricas/README.md) | Métricas consolidadas do semestre (M1–M3), versão sanitizada, sem dados brutos |

## Decisão registrada

**Henrique Bonatto será o único apresentador da Milestone 3** (decisão do usuário em 2026-11-29). As propostas anteriores de divisão entre quatro integrantes estão desconsideradas. O roteiro ainda não foi revisado. Ver [05-roteiros/DECISAO_APRESENTADOR_M3.md](05-roteiros/DECISAO_APRESENTADOR_M3.md).

## Classificações

| Classificação | Significado |
|---|---|
| **CANÔNICO** | Fonte vigente de referência (requisitos no GitHub; SQL V1/`.mwb` para o banco; Figma `Fluxo Final` para o protótipo) |
| **CORRIGIDO** | Versão posterior a uma auditoria, com correções aplicadas |
| **HISTÓRICO** | Versão anterior, preservada para consulta; não é base de implementação |
| **CANDIDATO** | Pronto para avaliação, ainda sem aprovação final |
| **DIDÁTICO** | Recorte ou simplificação feito para explicar; não é modelo canônico |
| **RASCUNHO** | Trabalho em andamento ou experimento |
| **NÃO HOMOLOGADO** | Sem homologação acadêmica ou aprovação humana registrada |

As classificações podem ser combinadas (por exemplo, `DIDÁTICO · CORRIGIDO · NÃO HOMOLOGADO`). Exportar um artefato **não** o promove a oficial.

## Inventário consolidado (2026-11-29)

| Item | Quantidade |
|---|---|
| Apresentações encontradas | 8: M1, Monitoria M1, M2 monitoria, M2 narrativa, cópia histórica da M2, M3 principal, M3 reserva, M3 em HTML |
| Frames das apresentações no Figma | 124 (15 M1 + 15 monitoria M1 + 32 M2C + 19 M2N + 17 cópia histórica + 15 M3 + 11 reserva); exportados para o acervo: 54 slides (14 M3 + 11 reserva + 18 M2N + 11 M2C) |
| Diagramas UML | 13 vigentes: 4 pranchas gerais (AT-G, UC-G, SQ-G, CL-G) + 9 por domínio (UC/CL/SQ-01…03); + 1 rascunho (CL-03) + 1 versão arquivada (CL-03 original); + 19 capturas históricas de 16/10 |
| Diagramas físicos de banco | 6 EER nativos do Workbench (PNG + SVG, canônicos) + 2 pranchas gerais (DB-G, EER-G) + 5 recortes DB-x e 5 EER incorporados da M2 + 5 recortes didáticos da M3 = 23 |
| Telas e estados do protótipo (Figma `Fluxo Final`) | 17 telas, 81 estados, 12 overlays, 16 frames da Pessoa Idosa (+ 4 do piloto e 12 não canônicos); laboratório M3: 15 frames |
| Modelos editáveis | 1 `.mwb`, 1 SQL consolidado, 3 arquivos Figma (canônico, histórico, M3) |
| Roteiros | 5 (rascunho de fala M3, notas M3, notas M2, roteiro preliminar HTML/MD de 28/11, roteiro assistido de homologação do PR #127) |
| Fontes acadêmicas | 4 referências (R67, R68, R69, R70), só por link |
| Arquivos novos no acervo | ver `new_files` no [manifesto](MANIFESTO_ARTEFATOS.json) (57 PNG + documentos) |
| Duplicações evitadas | 19 artefatos M2, 6 pranchas gerais, 12 EER nativos (PNG/SVG), SQL, `.mwb`, snapshots do protótipo e evidências: todos referenciados por link; nenhum PNG novo tem SHA-256 igual a um arquivo já versionado |

## Limitações

- **L-01 — Fotos da equipe:** os slides 02 da M2 (`6103:3673`, `6374:3326`) e da M3 (`2:12`) contêm fotografias dos integrantes. Como o repositório é público, eles **não foram exportados**; o texto foi extraído e o slide pode ser aberto no Figma por quem tem acesso.
- **L-02 — PDF consolidado:** não gerado. A exportação em PDF de página inteira incluiria os slides com fotos; o PDF pode ser gerado pelo próprio Figma pela equipe.
- **L-03 — SVG das pranchas do Figma:** não exportado. Os frames da UML são o formato editável; SVG existe só para os EER nativos do Workbench.
- **L-04 — Apresentações da M1 e da monitoria da M1:** catalogadas por referência, sem exportação (fora do escopo M2/M3 desta missão).
- **L-05 — Fontes acadêmicas:** não copiadas, por respeito às permissões de reprodução; apenas links para a cópia arquivada.
- **L-06 — Materiais só em PRs não mesclados (#126, #127, #137, #139):** referenciados por commit fixo; não foram copiados para não antecipar conteúdo não aprovado.
- **L-07 — Renderização:** os PNG são renders 1× do estado atual do Figma em 2026-11-29; o Figma pode mudar depois.

## Integridade e segurança

- SHA-256, dimensões e origem (arquivo Figma + nó) de cada arquivo novo estão no [manifesto](MANIFESTO_ARTEFATOS.json).
- Nenhuma URL temporária de exportação, credencial ou token foi gravada.
- Nada foi publicado no GitLab.
- Os arquivos Figma foram acessados só para leitura.
