# EER-G — Modelo nativo integral

[Prancha de referência EER-G no Figma](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6438-3326) · Frame `6438:3326`.

**Atenção:** a prancha Figma é um índice/acesso ao artefato original, **não** uma cópia do EER geral. O EER canônico já existia antes da modelagem geral.

Fontes reais:
- [EER geral SVG nativo](../../../entrega/sql-eer/diagrama_geral.svg)
- [EER geral PNG nativo](../../../entrega/sql-eer/diagrama_geral.png)
- [Arquivo Workbench editável .mwb](../../../entrega/sql-eer/rede_de_apoio_v1.mwb)
- [Relatório Workbench nativo e reabertura](../../../entrega/sql-eer/RELATORIO_WORKBENCH_NATIVO.md)

## Contagem comprovada
- **34 tabelas**, **79 chaves estrangeiras** do catálogo físico.
- **6 diagramas nativos** dentro do mesmo `.mwb`: geral (34/79); identidade e rede; agenda e tarefas; medicação; diário e consultas; suporte técnico.
- Cinco vistas temáticas já foram inseridas na apresentação anterior; o **geral** é a sexta vista e constitui o EER-G solicitado.
- Não duplicar visões como se fossem bancos distintos; não redesenhar as cardinalidades a partir de suposições.

**Uso na entrega:** abrir o SVG geral para exposição panorâmica e o `.mwb` para zoom técnico. A prancha Figma permite localizar as fontes, porém o conteúdo do diagrama integral está no arquivo nativo/versionado. Se a rubrica pedir EER embutido visualmente no Figma, essa etapa adicional precisa importar a exportação original sem substituição por imagem imprecisa.

## Versão candidata 4P.4 (V1.1)

> **Versão candidata visual — Rodada 4P.4 (2026-11-30).** Frame no Figma de trabalho `ljFSoPfNcvDgZtdR2sHmti`, página `M3 — Sincronização UML e relacional · Rodada 4P.4` (`8117:3326`). O original da M2/entrega geral continua no Figma canônico, sem alteração. Regras de origem: RC-01, RC-02, DC-01 e MIG-01, autorizadas individualmente pelo usuário e integradas na branch do PR #140; **sem** aprovação coletiva, validação da cliente ou homologação docente.

- **Frame:** [`8122:3453`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8122-3453) · exportações `entrega/m3-final-2026/img/uml/m3-4p4/EER-G-C_8122-3453.png` e `.svg`.
- **Indicadores:** 34 tabelas, **81** FKs (verificadas em MySQL 8.0.46 e 8.4.11), 6 vistas nativas.
- **Fonte:** `rede_de_apoio_v1_1_candidata.mwb` e `diagramas/diagrama_geral.svg` da pasta `entrega/sql-eer/v1-1-candidata-mig01/`; V1 histórica (79 FKs) citada e preservada.
