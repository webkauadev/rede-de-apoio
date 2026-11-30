# 03 — Banco de dados

Nenhum arquivo foi copiado: o banco já está versionado e esta página é o índice de acesso. **Não gerar outro modelo físico; não alterar o SQL.**

## Fonte física canônica (PR #125, mesclado; reexportação nativa PR #132)

| Artefato | Arquivo | Observação |
|---|---|---|
| SQL consolidado (34 tabelas) | [`entrega/sql-eer/01_schema_completo_v1.sql`](../../entrega/sql-eer/01_schema_completo_v1.sql) | Fonte da verdade física; MySQL 8.4 |
| Modelo MySQL Workbench | [`entrega/sql-eer/rede_de_apoio_v1.mwb`](../../entrega/sql-eer/rede_de_apoio_v1.mwb) | Formato editável; 6 diagramas nativos |
| Validação das 34 tabelas | [`entrega/sql-eer/02_validar_34_tabelas.sql`](../../entrega/sql-eer/02_validar_34_tabelas.sql) | Consulta de verificação |
| Manifesto estrutural | [`entrega/sql-eer/02_manifest_estrutura.json`](../../entrega/sql-eer/02_manifest_estrutura.json) | Contagens |
| Metadados extraídos do MySQL | [`estrutura_fisica.json`](../../entrega/sql-eer/estrutura_fisica.json) · [`validacao_sql_real.json`](../../entrega/sql-eer/validacao_sql_real.json) | Importação real em MySQL 8.4.11 |
| Testes estruturais (8 negativos, 13/10/2026) | [`testes_estruturais.json`](../../entrega/sql-eer/testes_estruturais.json) · [`evidencias_integridade.json`](../../entrega/sql-eer/evidencias_integridade.json) | Todos PASS, com rollback |
| Relatórios | [`RELATORIO_FINAL.md`](../../entrega/sql-eer/RELATORIO_FINAL.md) · [`RELATORIO_WORKBENCH_NATIVO.md`](../../entrega/sql-eer/RELATORIO_WORKBENCH_NATIVO.md) | Validação de outubro de 2026 |
| Evidências do Workbench | [`entrega/sql-eer/evidencias-workbench/`](../../entrega/sql-eer/evidencias-workbench/) · [`workbench_*.json`](../../entrega/sql-eer/workbench_vistas.json) | Comparação SQL↔MWB sem diferenças |
| Relacionamentos de referência | [`03_relacionamentos_referencia.dot`](../../entrega/sql-eer/03_relacionamentos_referencia.dot) | Graphviz |
| Ferramentas de validação | [`entrega/sql-eer/tools/`](../../entrega/sql-eer/tools/) | Scripts usados nas evidências |

## Diagramas (PNG + SVG nativos)

Geral, Identidade e rede, Agenda e tarefas, Medicação, Diário e consultas, Suporte técnico — em [`entrega/sql-eer/`](../../entrega/sql-eer/) (`diagrama_*.png` e `diagrama_*.svg`). Recortes DB-A, DB-B, DB-C1, DB-C2, DB-D, DB-G, os EER incorporados e o EER-G estão no [catálogo de diagramas](../CATALOGO_DIAGRAMAS.md).

## Dicionários e documentação

| Documento | Local | Estado |
|---|---|---|
| Dicionário de dados físico (V1: 305 colunas; anexo da V1.1 candidata: 310) | [`entrega/m3-final-2026/DICIONARIO_DE_DADOS_V1.md`](../../entrega/m3-final-2026/DICIONARIO_DE_DADOS_V1.md) | Gerado do SQL; pacote congelado |
| Matriz de rastreabilidade técnica | [`entrega/m3-final-2026/MATRIZ_RASTREABILIDADE_TECNICA.md`](../../entrega/m3-final-2026/MATRIZ_RASTREABILIDADE_TECNICA.md) | Pacote congelado |
| Capítulo 16 do projeto (modelo lógico e físico, cardinalidades) | [`entrega/m3-final-2026/projeto.md`](../../entrega/m3-final-2026/projeto.md) | Pacote congelado |
| Decisões homologadas DB-001…DB-035 | [`docs/10_IMPLEMENTACAO/DECISOES_V1_HOMOLOGADAS.md`](../../docs/10_IMPLEMENTACAO/DECISOES_V1_HOMOLOGADAS.md) | Canônico |
| Planejamento e dicionário preliminar (49 documentos) | [`docs/09_BANCO_DE_DADOS/`](../../docs/09_BANCO_DE_DADOS/README.md) | Planejamento; o SQL V1 prevalece |
| Auditoria RN/RF/US × 34 tabelas | PR #126 (rascunho, não mesclado) @ [`2808cf9`](https://github.com/webkauadev/rede-de-apoio/tree/2808cf9ca9ab6142bd8ca70724c110eff02ff6d9/docs) | ANALÍTICO · NÃO HOMOLOGADO |
| Runbook e checklist da entrega SQL/EER | [`docs/11_ENTREGA_SQL_EER/`](../../docs/11_ENTREGA_SQL_EER/README.md) | Histórico de execução |
| Protótipo físico anterior (30 tabelas) | [`database/mysql/`](../../database/mysql/README.md) | HISTÓRICO; não usar para a entrega de 34 tabelas |
| Cópias íntegras no pacote acadêmico | [`entrega/m3-final-2026/arquivos/`](../../entrega/m3-final-2026/arquivos/SHA256SUMS) | SHA-256 idêntico às fontes |

## V1.1 candidata (Rodadas 4P.2 a 4P.4)

SQL, modelo Workbench, extração física e seis vistas em `entrega/sql-eer/v1-1-candidata-mig01/` (34 tabelas, 310 colunas, 81 FKs, 56 CHECKs, 156 índices), validados em MySQL 8.0.46 e 8.4.11. Recortes candidatos DB-B, DB-G e EER-G em `entrega/m3-final-2026/img/uml/m3-4p4/`. Candidata, sujeita à aprovação coletiva; a V1 acima continua histórica.
