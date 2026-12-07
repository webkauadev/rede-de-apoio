# Estados por Tela

Complementa `SCREENS_CATALOG.md`, que declarava estados apenas para T01 e T02.

## Regra

`STATE = PAGE BASE + DELTA MÍNIMO`

Estado não é tela. No Figma, estado é **variante ou frame derivado** da página base,
nomeado `Txx / Estado`. Nunca um design independente.

## Conjunto canônico

| Estado | Quando aplicar | Delta permitido |
|---|---|---|
| `Default` | conteúdo presente | — (é a página base) |
| `Loading` | busca inicial de dados | área de conteúdo vira skeleton; shell intacto |
| `Empty` | consulta válida, zero resultados | área de conteúdo vira bloco de ausência; shell intacto |
| `Error` | falha de carga ou validação | mensagem + campo afetado, ou bloco de falha na área de conteúdo |
| `Success` | confirmação de ação | Toast sobre a página base; nada mais muda |

`Success` é sempre Toast, nunca tela. `Empty` só existe onde a lista pode estar vazia.

## Aplicação

Preenchido apenas para telas com origem funcional rastreada.
Telas em P08/P09 ficam em branco até terem RF/US — declarar estado antes de
existir requisito seria inventar comportamento.

| Tela | Default | Loading | Empty | Error | Success | Origem |
|---|---|---|---|---|---|---|
| T01 Login | ✓ | ✓ | — | ✓ | — | catálogo existente |
| T02 Cadastro | ✓ | ✓ | — | ✓ | ✓ | catálogo existente |
| T06 Diário | ✓ | ✓ | ✓ | ✓ | ✓ | RF11 / RF13 |
| T16 Preferências | pendente P08 | | | | | RF27 sem US |
| T17 Auditoria | pendente P01 | | | | | RF29 / US033 sem texto |
| Demais | pendente P09 | | | | | sem origem |

<a id="estados-do-protótipo-candidato-rodada-4p2"></a>

## Estados do protótipo de demonstração (Rodada 4P.2)

> **Especificação acadêmica da M3.** A aprovação das decisões técnicas e funcionais da especificação final foi confirmada pelo responsável pelo projeto em nome da equipe. A homologação docente, a avaliação institucional da cliente e a situação do PR #140 têm registros próprios. A baseline anterior conserva seu conteúdo. Origem e justificativa: [`entrega/m3-final-2026/DECISOES_E_REGRAS_CANDIDATAS_M3.md`](../../entrega/m3-final-2026/DECISOES_E_REGRAS_CANDIDATAS_M3.md).

Protótipo de demonstração: Figma de trabalho `arquivo institucional`, página `M3 — Protótipo Candidato · Rodada 4P` (`8098:3326`). É uma cópia isolada da versão B; o protótipo canônico (`Fluxo Final`) não foi alterado. A conferência registrada foi estrutural.

| Tela | Estado documentado | Regra |
|---|---|---|
| T04 | Solicitação cancelada pelo solicitante (`8099:4437`) | RC-01 |
| T04 / E07 | Resposta rejeitada: solicitação invalidada (`8099:4571`) | RC-02 |
| T04 / E07 | E07-409 — resposta não aplicada, conflito como resultado (`8106:12570`) | DB-006, C-T09 |
| T08 | E16-H histórico, E16-Co correção, E16-V histórico versionado e E16-N acesso negado da administração (`8106:12637`, `8106:12704`, `8106:12771`, `8106:12838`) | RNF02, RNF01, DB-038 |
| T06, T07, T08, T09, T10, T11, T15, T17 | Formulários e listas alinhados ao modelo (tipos do diário, apresentação do medicamento, responsável opcional, consulta × recomendação, ficha de emergência textual, categoria e papéis na auditoria) | D-09 |
| T03–T15 (Pessoa Idosa) | Jornada somente leitura copiada da versão B (início `8113:27936`), com as rotas de ações de escrita ocultas removidas | RF30, RN-009 |

<a id="exportações-e-pontos-de-partida-do-protótipo-candidato-rodada-4p4"></a>

## Exportações históricas e pontos de partida (Rodada 4P.4)

- **Exportações:** 17 telas base e 32 estados das nove jornadas em `entrega/m3-final-2026/img/prototipo/candidato-4p4/` (PNG 390×844; o nome termina no Node ID). Índice por jornada: `entrega/m3-final-2026/projeto.md`, seção 15.7.3.
- **Pontos de partida:** nove, um por jornada (Entrada; Troca — solicitante; Troca — destinatária; Medicamentos e administração; Diário; Tarefas; Consultas e recomendações; Auditoria; Pessoa Idosa — somente leitura). O duplicado "Flow 2" da Pessoa Idosa foi removido nesta rodada.
- **Registro estruturado:** `docs/07_AI_CONTEXT/STATE_MATRIX.yaml`, bloco `candidate_states_4p4`.
- **Regra:** STATE = PAGE BASE + DELTA MÍNIMO; o 409 é resultado da operação, não estado. Navegação ao vivo não executada; teste humano pendente (L17).
