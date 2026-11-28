# Manifesto da entrega acadêmica — M3

**Projeto:** Rede de Apoio a Cuidadores de Idosos · **Entrega:** Milestone 3 (Final), 2026 · **Rodada:** 4K (2026-11-28)

> Este manifesto lista cada arquivo do pacote acadêmico, sua origem, versão e estado. **Nenhuma fonte original foi movida, apagada ou alterada:** os arquivos copiados continuam em seus locais no repositório, e as cópias têm SHA-256 idêntico ao da fonte ([`arquivos/SHA256SUMS`](arquivos/SHA256SUMS)). As exportações do Figma foram feitas só por leitura; nenhum frame foi editado.

## 1. Estrutura do pacote

O pacote segue o modelo de documentação da disciplina e usa só caminhos relativos, para poder ser transferido ao GitLab institucional sem ajustes de caminho local.

```text
entrega/m3-final-2026/
├── README.md                          apresentação, equipe, índice
├── projeto.md                         documento principal (25 capítulos)
├── caracteristicas_requisitos.md      qualidade dos requisitos
├── MANIFESTO_ENTREGA_ACADEMICA.md      este arquivo
├── (documentos complementares: pendências, fontes do AVA, rastreabilidade, dicionário, auditoria, apresentação)
├── img/
│   ├── prototipo/   26 PNG (T01–T17 e estados)
│   ├── sitemap/     1 PNG
│   ├── uml/         6 pranchas gerais (AT-G, UC-G, SQ-G, CL-G, DB-G, EER-G)
│   │   └── m2/      19 diagramas por domínio da M2
│   └── banco/       12 exportações nativas do Workbench (PNG e SVG)
└── arquivos/
    ├── sql/         SQL consolidado V1
    ├── workbench/   modelo .mwb
    ├── SHA256SUMS   integridade de todos os arquivos de img/ e arquivos/
    └── .gitattributes  desliga a checagem de espaços só para a cópia do SQL, que termina com linha em branco como o original
```

**Não há `LICENSE`:** o modelo prevê licença MIT, mas a licença do modelo pertence a outros autores e a equipe ainda não decidiu a sua (L33). Nenhum arquivo de licença foi criado.

## 2. Artefatos incorporados

### Protótipo

| Nome | Tipo | Localização no pacote | Fonte original | Versão | Estado | Editável | Pendência | Verificação |
|---|---|---|---|---|---|---|---|---|
| T01-CREDENCIAIS-INVALIDAS | PNG (390×844) | [`img/prototipo/T01-CREDENCIAIS-INVALIDAS.png`](img/prototipo/T01-CREDENCIAIS-INVALIDAS.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T01-CREDENCIAIS-INVALIDAS.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T01 | PNG (390×844) | [`img/prototipo/T01.png`](img/prototipo/T01.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T01.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T02 | PNG (390×844) | [`img/prototipo/T02.png`](img/prototipo/T02.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T02.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T03-PESSOA-IDOSA | PNG (390×844) | [`img/prototipo/T03-PESSOA-IDOSA.png`](img/prototipo/T03-PESSOA-IDOSA.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T03-PESSOA-IDOSA.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T03 | PNG (390×844) | [`img/prototipo/T03.png`](img/prototipo/T03.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T03.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T04 | PNG (390×844) | [`img/prototipo/T04.png`](img/prototipo/T04.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T04.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T05 | PNG (390×844) | [`img/prototipo/T05.png`](img/prototipo/T05.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T05.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T06-NOVO-REGISTRO | PNG (390×844) | [`img/prototipo/T06-NOVO-REGISTRO.png`](img/prototipo/T06-NOVO-REGISTRO.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T06-NOVO-REGISTRO.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T06 | PNG (390×844) | [`img/prototipo/T06.png`](img/prototipo/T06.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T06.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T07 | PNG (390×844) | [`img/prototipo/T07.png`](img/prototipo/T07.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T07.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T08-CADASTRAR-MEDICAMENTO | PNG (390×844) | [`img/prototipo/T08-CADASTRAR-MEDICAMENTO.png`](img/prototipo/T08-CADASTRAR-MEDICAMENTO.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T08-CADASTRAR-MEDICAMENTO.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T08 | PNG (390×844) | [`img/prototipo/T08.png`](img/prototipo/T08.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T08.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T09-NOVA-TAREFA | PNG (390×844) | [`img/prototipo/T09-NOVA-TAREFA.png`](img/prototipo/T09-NOVA-TAREFA.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T09-NOVA-TAREFA.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T09 | PNG (390×844) | [`img/prototipo/T09.png`](img/prototipo/T09.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T09.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T10-NOVO-REGISTRO | PNG (390×844) | [`img/prototipo/T10-NOVO-REGISTRO.png`](img/prototipo/T10-NOVO-REGISTRO.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T10-NOVO-REGISTRO.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T10 | PNG (390×844) | [`img/prototipo/T10.png`](img/prototipo/T10.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T10.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T11-NOVO-COMPROMISSO | PNG (390×844) | [`img/prototipo/T11-NOVO-COMPROMISSO.png`](img/prototipo/T11-NOVO-COMPROMISSO.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T11-NOVO-COMPROMISSO.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T11 | PNG (390×844) | [`img/prototipo/T11.png`](img/prototipo/T11.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T11.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T12 | PNG (390×844) | [`img/prototipo/T12.png`](img/prototipo/T12.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T12.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T13-PESSOA-IDOSA | PNG (390×844) | [`img/prototipo/T13-PESSOA-IDOSA.png`](img/prototipo/T13-PESSOA-IDOSA.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T13-PESSOA-IDOSA.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T13 | PNG (390×844) | [`img/prototipo/T13.png`](img/prototipo/T13.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T13.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T14 | PNG (390×844) | [`img/prototipo/T14.png`](img/prototipo/T14.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T14.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T15 | PNG (390×844) | [`img/prototipo/T15.png`](img/prototipo/T15.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T15.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T16 | PNG (390×844) | [`img/prototipo/T16.png`](img/prototipo/T16.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T16.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T17-ACESSO-NEGADO | PNG (390×844) | [`img/prototipo/T17-ACESSO-NEGADO.png`](img/prototipo/T17-ACESSO-NEGADO.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T17-ACESSO-NEGADO.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |
| T17 | PNG (390×844) | [`img/prototipo/T17.png`](img/prototipo/T17.png) | `docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/assets/T17.png` (Figma `Fluxo Final`, `5926:1014`) | snapshot de 2026-10-09 (`cb3a247`) | Cópia íntegra; Figma atual não conferido | Figma (link) | L16 | SHA-256 = fonte |

### Site Map

| Nome | Tipo | Localização no pacote | Fonte original | Versão | Estado | Editável | Pendência | Verificação |
|---|---|---|---|---|---|---|---|---|
| Site Map | PNG (1440×1304) | [`img/sitemap/SiteMap_5003-42.png`](img/sitemap/SiteMap_5003-42.png) | Figma, página `SiteMap` (`5003:3`), frame [`5003:42`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5003-42); registrado em `FIGMA_REGISTRY.yaml` | exportado em 2026-11-28 | Exportação atual | Figma (link) | — | PNG válido |

### Pranchas gerais

| Nome | Tipo | Localização no pacote | Fonte original | Versão | Estado | Editável | Pendência | Verificação |
|---|---|---|---|---|---|---|---|---|
| AT-G — Diagrama de atividades geral | PNG (3800×3920) | [`img/uml/AT-G_6431-3326.png`](img/uml/AT-G_6431-3326.png) | Figma, página `Modelagem Geral — Entrega Final` (`6430:3326`), frame [`6431:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6431-3326) | exportado em 2026-11-28 | Aceite documental com ressalvas (27/10/2026); não homologado | Figma (link) | L20 | PNG válido |
| UC-G — Diagrama de casos de uso geral | PNG (5000×3540) | [`img/uml/UC-G_6432-3326.png`](img/uml/UC-G_6432-3326.png) | Figma, página `Modelagem Geral — Entrega Final` (`6430:3326`), frame [`6432:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6432-3326) | exportado em 2026-11-28 | Aceite documental com ressalvas (27/10/2026); não homologado | Figma (link) | L20 | PNG válido |
| SQ-G — Diagrama de sequência geral | PNG (4850×3600) | [`img/uml/SQ-G_6433-3326.png`](img/uml/SQ-G_6433-3326.png) | Figma, página `Modelagem Geral — Entrega Final` (`6430:3326`), frame [`6433:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6433-3326) | exportado em 2026-11-28 | Aceite documental com ressalvas (27/10/2026); não homologado | Figma (link) | L20 | PNG válido |
| CL-G — Diagrama de classes geral | PNG (4930×3780) | [`img/uml/CL-G_6434-3326.png`](img/uml/CL-G_6434-3326.png) | Figma, página `Modelagem Geral — Entrega Final` (`6430:3326`), frame [`6434:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6434-3326) | exportado em 2026-11-28 | Aceite documental com ressalvas (27/10/2026); não homologado | Figma (link) | L20 | PNG válido |
| DB-G — Modelo físico seletivo (DER) | PNG (5500×3780) | [`img/uml/DB-G_6435-3326.png`](img/uml/DB-G_6435-3326.png) | Figma, página `Modelagem Geral — Entrega Final` (`6430:3326`), frame [`6435:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6435-3326) | exportado em 2026-11-28 | Aceite documental com ressalvas (27/10/2026); não homologado | Figma (link) | L23 | PNG válido |
| EER-G — Prancha-índice do EER | PNG (3600×2360) | [`img/uml/EER-G_6438-3326.png`](img/uml/EER-G_6438-3326.png) | Figma, página `Modelagem Geral — Entrega Final` (`6430:3326`), frame [`6438:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6438-3326) | exportado em 2026-11-28 | Aceite documental com ressalvas (27/10/2026); não homologado | Figma (link) | L20 | PNG válido |

### Diagramas por domínio (M2)

| Nome | Tipo | Localização no pacote | Fonte original | Versão | Estado | Editável | Pendência | Verificação |
|---|---|---|---|---|---|---|---|---|
| UC-01 | PNG (1920×1080) | [`img/uml/m2/UC-01_6250-3484.png`](img/uml/m2/UC-01_6250-3484.png) | Figma, frame [`6250:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6250-3484) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido |
| CL-01 | PNG (1920×1080) | [`img/uml/m2/CL-01_6255-3484.png`](img/uml/m2/CL-01_6255-3484.png) | Figma, frame [`6255:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6255-3484) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido; difere da captura histórica |
| SQ-01 | PNG (1920×1080) | [`img/uml/m2/SQ-01_6257-3484.png`](img/uml/m2/SQ-01_6257-3484.png) | Figma, frame [`6257:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6257-3484) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido; difere da captura histórica |
| DB-A | PNG (1920×1080) | [`img/uml/m2/DB-A_6259-3484.png`](img/uml/m2/DB-A_6259-3484.png) | Figma, frame [`6259:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6259-3484) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido; difere da captura histórica |
| EER-A | PNG (1920×1080) | [`img/uml/m2/EER-A_6238-3578.png`](img/uml/m2/EER-A_6238-3578.png) | Figma, frame [`6238:3578`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6238-3578) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido; difere da captura histórica |
| UC-02 | PNG (1920×1080) | [`img/uml/m2/UC-02_6262-3484.png`](img/uml/m2/UC-02_6262-3484.png) | Figma, frame [`6262:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6262-3484) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido; difere da captura histórica |
| CL-02 | PNG (1920×1080) | [`img/uml/m2/CL-02_6263-3484.png`](img/uml/m2/CL-02_6263-3484.png) | Figma, frame [`6263:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6263-3484) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido; difere da captura histórica |
| SQ-02 | PNG (1920×1080) | [`img/uml/m2/SQ-02_6265-3484.png`](img/uml/m2/SQ-02_6265-3484.png) | Figma, frame [`6265:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6265-3484) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido; difere da captura histórica |
| DB-B | PNG (1920×1080) | [`img/uml/m2/DB-B_6266-3484.png`](img/uml/m2/DB-B_6266-3484.png) | Figma, frame [`6266:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6266-3484) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido; difere da captura histórica |
| EER-B | PNG (1920×1080) | [`img/uml/m2/EER-B_6268-3484.png`](img/uml/m2/EER-B_6268-3484.png) | Figma, frame [`6268:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6268-3484) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido; difere da captura histórica |
| UC-03 | PNG (1920×1080) | [`img/uml/m2/UC-03_6270-3484.png`](img/uml/m2/UC-03_6270-3484.png) | Figma, frame [`6270:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6270-3484) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido; difere da captura histórica |
| CL-03 | PNG (1920×1080) | [`img/uml/m2/CL-03_6272-3484.png`](img/uml/m2/CL-03_6272-3484.png) | Figma, frame [`6272:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6272-3484) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido; difere da captura histórica |
| SQ-03 | PNG (1920×1080) | [`img/uml/m2/SQ-03_6273-3484.png`](img/uml/m2/SQ-03_6273-3484.png) | Figma, frame [`6273:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6273-3484) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido; difere da captura histórica |
| DB-C1 | PNG (1920×1080) | [`img/uml/m2/DB-C1_6275-3484.png`](img/uml/m2/DB-C1_6275-3484.png) | Figma, frame [`6275:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6275-3484) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido; difere da captura histórica |
| EER-C1 | PNG (1920×1080) | [`img/uml/m2/EER-C1_6278-3484.png`](img/uml/m2/EER-C1_6278-3484.png) | Figma, frame [`6278:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6278-3484) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido; difere da captura histórica |
| DB-C2 | PNG (1920×1080) | [`img/uml/m2/DB-C2_6276-3484.png`](img/uml/m2/DB-C2_6276-3484.png) | Figma, frame [`6276:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6276-3484) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido; difere da captura histórica |
| EER-C2 | PNG (1920×1080) | [`img/uml/m2/EER-C2_6278-3565.png`](img/uml/m2/EER-C2_6278-3565.png) | Figma, frame [`6278:3565`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6278-3565) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido; difere da captura histórica |
| DB-D | PNG (1920×1080) | [`img/uml/m2/DB-D_6287-3485.png`](img/uml/m2/DB-D_6287-3485.png) | Figma, frame [`6287:3485`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6287-3485) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido; difere da captura histórica |
| EER-D | PNG (1920×1080) | [`img/uml/m2/EER-D_6288-3484.png`](img/uml/m2/EER-D_6288-3484.png) | Figma, frame [`6288:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6288-3484) (registrado em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | estado atual, exportado em 2026-11-28 | Versão corrigida após a auditoria de 16/10/2026; não homologada | Figma (link) | L20 | PNG válido; difere da captura histórica |

### EER (Workbench)

| Nome | Tipo | Localização no pacote | Fonte original | Versão | Estado | Editável | Pendência | Verificação |
|---|---|---|---|---|---|---|---|---|
| agenda tarefas | PNG (1479×1366) | [`img/banco/diagrama_agenda_tarefas.png`](img/banco/diagrama_agenda_tarefas.png) | `entrega/sql-eer/diagrama_agenda_tarefas.png` (exportação nativa do MySQL Workbench CE 8.0.47) | reabertura de 2026-10-16 (`04e7f98`) | Cópia íntegra | `arquivos/workbench/rede_de_apoio_v1.mwb` | L23 | SHA-256 = fonte |
| agenda tarefas | SVG | [`img/banco/diagrama_agenda_tarefas.svg`](img/banco/diagrama_agenda_tarefas.svg) | `entrega/sql-eer/diagrama_agenda_tarefas.svg` (exportação nativa do MySQL Workbench CE 8.0.47) | reabertura de 2026-10-16 (`04e7f98`) | Cópia íntegra | `arquivos/workbench/rede_de_apoio_v1.mwb` | L23 | SHA-256 = fonte |
| diario consultas | PNG (1488×1412) | [`img/banco/diagrama_diario_consultas.png`](img/banco/diagrama_diario_consultas.png) | `entrega/sql-eer/diagrama_diario_consultas.png` (exportação nativa do MySQL Workbench CE 8.0.47) | reabertura de 2026-10-16 (`04e7f98`) | Cópia íntegra | `arquivos/workbench/rede_de_apoio_v1.mwb` | L23 | SHA-256 = fonte |
| diario consultas | SVG | [`img/banco/diagrama_diario_consultas.svg`](img/banco/diagrama_diario_consultas.svg) | `entrega/sql-eer/diagrama_diario_consultas.svg` (exportação nativa do MySQL Workbench CE 8.0.47) | reabertura de 2026-10-16 (`04e7f98`) | Cópia íntegra | `arquivos/workbench/rede_de_apoio_v1.mwb` | L23 | SHA-256 = fonte |
| geral | PNG (3351×3069) | [`img/banco/diagrama_geral.png`](img/banco/diagrama_geral.png) | `entrega/sql-eer/diagrama_geral.png` (exportação nativa do MySQL Workbench CE 8.0.47) | reabertura de 2026-10-16 (`04e7f98`) | Cópia íntegra | `arquivos/workbench/rede_de_apoio_v1.mwb` | L23 | SHA-256 = fonte |
| geral | SVG | [`img/banco/diagrama_geral.svg`](img/banco/diagrama_geral.svg) | `entrega/sql-eer/diagrama_geral.svg` (exportação nativa do MySQL Workbench CE 8.0.47) | reabertura de 2026-10-16 (`04e7f98`) | Cópia íntegra | `arquivos/workbench/rede_de_apoio_v1.mwb` | L23 | SHA-256 = fonte |
| identidade rede | PNG (1479×1182) | [`img/banco/diagrama_identidade_rede.png`](img/banco/diagrama_identidade_rede.png) | `entrega/sql-eer/diagrama_identidade_rede.png` (exportação nativa do MySQL Workbench CE 8.0.47) | reabertura de 2026-10-16 (`04e7f98`) | Cópia íntegra | `arquivos/workbench/rede_de_apoio_v1.mwb` | L23 | SHA-256 = fonte |
| identidade rede | SVG | [`img/banco/diagrama_identidade_rede.svg`](img/banco/diagrama_identidade_rede.svg) | `entrega/sql-eer/diagrama_identidade_rede.svg` (exportação nativa do MySQL Workbench CE 8.0.47) | reabertura de 2026-10-16 (`04e7f98`) | Cópia íntegra | `arquivos/workbench/rede_de_apoio_v1.mwb` | L23 | SHA-256 = fonte |
| medicacao | PNG (1479×1366) | [`img/banco/diagrama_medicacao.png`](img/banco/diagrama_medicacao.png) | `entrega/sql-eer/diagrama_medicacao.png` (exportação nativa do MySQL Workbench CE 8.0.47) | reabertura de 2026-10-16 (`04e7f98`) | Cópia íntegra | `arquivos/workbench/rede_de_apoio_v1.mwb` | L23 | SHA-256 = fonte |
| medicacao | SVG | [`img/banco/diagrama_medicacao.svg`](img/banco/diagrama_medicacao.svg) | `entrega/sql-eer/diagrama_medicacao.svg` (exportação nativa do MySQL Workbench CE 8.0.47) | reabertura de 2026-10-16 (`04e7f98`) | Cópia íntegra | `arquivos/workbench/rede_de_apoio_v1.mwb` | L23 | SHA-256 = fonte |
| suporte tecnico | PNG (1491×1412) | [`img/banco/diagrama_suporte_tecnico.png`](img/banco/diagrama_suporte_tecnico.png) | `entrega/sql-eer/diagrama_suporte_tecnico.png` (exportação nativa do MySQL Workbench CE 8.0.47) | reabertura de 2026-10-16 (`04e7f98`) | Cópia íntegra | `arquivos/workbench/rede_de_apoio_v1.mwb` | L23 | SHA-256 = fonte |
| suporte tecnico | SVG | [`img/banco/diagrama_suporte_tecnico.svg`](img/banco/diagrama_suporte_tecnico.svg) | `entrega/sql-eer/diagrama_suporte_tecnico.svg` (exportação nativa do MySQL Workbench CE 8.0.47) | reabertura de 2026-10-16 (`04e7f98`) | Cópia íntegra | `arquivos/workbench/rede_de_apoio_v1.mwb` | L23 | SHA-256 = fonte |

### Modelos editáveis

| Nome | Tipo | Localização no pacote | Fonte original | Versão | Estado | Editável | Pendência | Verificação |
|---|---|---|---|---|---|---|---|---|
| SQL consolidado V1 (34 tabelas, 79 FKs) | SQL | [`arquivos/sql/01_schema_completo_v1.sql`](arquivos/sql/01_schema_completo_v1.sql) | `entrega/sql-eer/01_schema_completo_v1.sql` | `a5ca4aa` (2026-10-13/16) | Cópia íntegra; a fonte original continua em `entrega/sql-eer/` | o próprio arquivo | L22, L23 | SHA-256 = fonte |
| Modelo MySQL Workbench V1 (6 diagramas) | MWB | [`arquivos/workbench/rede_de_apoio_v1.mwb`](arquivos/workbench/rede_de_apoio_v1.mwb) | `entrega/sql-eer/rede_de_apoio_v1.mwb` | `04e7f98` (2026-10-13/16) | Cópia íntegra; a fonte original continua em `entrega/sql-eer/` | o próprio arquivo | L22, L23 | SHA-256 = fonte |

**Legibilidade:** as pranchas gerais foram exportadas no tamanho nativo (até 5500 px de largura). Os 19 diagramas da M2 são pranchas de apresentação de 1920×1080; para ler os EER em detalhe, use as exportações nativas de `img/banco/` (SVG vetorial). As capturas históricas de 16/10/2026 continuam em `docs/uml/auditoria-final/evidencias/` e não foram copiadas, porque o pacote usa o estado atual.

## 3. Fontes Figma registradas e não incorporadas

Arquivo canônico: [`tcyj2fkTXei2CJbqaRxqCp`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/). Editar ou exportar o arquivo `.fig` exige acesso ao Figma; o link é a fonte editável.

| Página ou arquivo | Node | Natureza | Tratamento no pacote |
|---|---|---|---|
| Fluxo Final | [`5926:1014`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-1014) | Protótipo canônico | Representado pelo snapshot de 09/10/2026 (`img/prototipo/`); conferência com o estado atual pendente (L16) |
| Fluxo Final — CORREÇÕES AUDITORIA | [`6223:6270`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6223-6270) | Versões corrigidas das telas e estados (inclui seções `LEGACY` e `NON-CANONICAL`) | Não exportado; depende da conferência da L16 para decidir qual versão representa o protótipo final |
| Apresentação — Milestone 2 · Protótipo e Modelagem | [`6103:3636`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6103-3636) | Apresentação da M2 | Não incorporada; a apresentação da M3 tem missão própria |
| Apresentação Final — Milestone 2 · Narrativa 15 min | [`6330:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6330-3326) | Apresentação da M2 | Não incorporada |
| Modelagem Geral — Entrega Final | [`6430:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6430-3326) | Pranchas gerais | **Incorporadas** (`img/uml/`) |
| M3 — Rascunho CL-03 / AUD-M2-008 | [`6466:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6466-3326) | Rascunho: o próprio frame se declara "revisão geométrica isolada — não homologada" | **Não incorporado**; não é artefato aprovado |
| M3 — Lab de navegação E06 E07 E16 (simulação) | [`6480:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6480-3326) | Laboratório com dados fictícios ("SIMULAÇÃO ACADÊMICA") | **Não incorporado**; não é protótipo canônico |
| Arquivo de trabalho histórico | `ljFSoPfNcvDgZtdR2sHmti` | Arquivo de trabalho anterior | Não consultado nesta rodada; registrado só como origem histórica |

## 4. Materiais ainda ausentes

| Material | Situação | Pendência |
|---|---|---|
| Diagramas de máquina de estados | Não existem; decisão pendente sobre criá-los ou registrá-los como não aplicáveis | L19 |
| Diagramas de atividades por domínio | Só existe o AT-G (geral) | L19, L20 |
| Exportação do protótipo no estado atual do Figma | O pacote usa o snapshot de 09/10/2026 | L16 |
| Arquivo editável `.fig` ou outro formato acordado | Só o link do Figma; o formato de entrega não foi decidido (D6) | L32 |
| `LICENSE` | Não criado: depende de decisão da equipe | L33 |
| PDF e transcrição da aula de UML | Não versionados nem localizados | L05 |
| Apresentação final definitiva, autoavaliação 360° e avaliação da cliente | Fora do pacote de imagens | L29, L30, L08 |

## 5. Totais

- **Arquivos em `img/` e `arquivos/`:** 66 (mais o `SHA256SUMS`).
- **Cópias de arquivos do repositório:** 40, todas com SHA-256 idêntico ao da fonte.
- **Exportações do Figma:** 26 (6 pranchas gerais, 19 diagramas da M2 e o Site Map).
- **Tamanho:** 10.6 MB.
