# Auditoria individual dos diagramas — complemento da Rodada 4P.4

> **Natureza:** auditoria técnica e visual, diagrama por diagrama, de **todos** os diagramas da entrega candidata, inclusive os não modificados nas Rodadas 4P a 4P.4. Ela responde à aprovação parcial da 4P.4 pela auditoria (ChatGPT).
> **Data:** 30/11/2026. **Escopo funcional:** inalterado. Não há nova regra, requisito ou decisão.
> **Estado:** candidato, na branch do PR #140 (Draft). Não é aprovação coletiva, validação da cliente nem homologação docente.

## 1. Método

O validador, os checksums e a simples existência de exportações **não** contam como evidência de qualidade. A evidência é:

1. **Inspeção visual.** Cada diagrama foi aberto no PNG exportado. As regiões suspeitas foram ampliadas em recortes 1:1 ou 2x.
2. **Análise geométrica somente leitura.** Um script no Figma percorreu cada frame e listou três coisas:
   - textos que se sobrepõem;
   - conectores que atravessam textos;
   - textos que não cabem na caixa.

   No arquivo protegido `tcyj2fkTXei2CJbqaRxqCp`, nada foi editado. Cada sinalização foi conferida no recorte, e as falsas (caixa de texto maior que o texto, ponta de seta tocando um losango) foram descartadas.
3. **Correspondência com as fontes.**
   - **Classes e casos de uso:** especificações em `docs/uml/`.
   - **Recortes relacionais:** SQL V1 ou V1.1 e `estrutura_fisica*.json`.
   - **Diagramas candidatos:** regras candidatas (RC-01, RC-02, DC-01, MIG-01).
   - **Verificações semânticas anteriores:** em [REVISAO_TECNICA_UML_E_BANCO_M3.md](REVISAO_TECNICA_UML_E_BANCO_M3.md), seções 3, 5, 14–18. Elas são citadas, não refeitas.

**Correções e originais:**
- **Onde as correções foram feitas:** só no Figma de trabalho `ljFSoPfNcvDgZtdR2sHmti`, página `8117:3326`.
- **Defeito no original protegido:** o original da M2 ou da prancha geral fica intacto. A correção é uma **versão candidata de correção visual**, sem mudança semântica, com o mesmo nome e o sufixo `-C`.
- **Exportações:** as dos candidatos estão em [`img/uml/m3-4p4/`](img/uml/m3-4p4/).

**Colunas das tabelas:**
- **Sem.:** correção semântica.
- **Not.:** notação.
- **Rel.:** relacionamentos.
- **Card.:** cardinalidades.
- **Con.:** conectores.
- **Sobr.:** sobreposições.
- **Cort.:** textos cortados.
- **Leg.:** legibilidade.
- **Fontes:** correspondência com as fontes.
- **Evid.:** evidência visual.

**Resultados possíveis:**
- **Aprovado:** nenhum defeito concreto.
- **Aprovado c/ ressalva:** sem defeito, com limitação declarada.
- **Corrigido:** defeito eliminado nesta rodada.
- **Original c/ defeito → X-C:** o original protegido mantém o defeito, e a correção está no candidato X-C.

## 2. Achados da auditoria parcial — situação

| # | Achado | Situação | Evidência |
|---|---|---|---|
| 1 | CL-02-C: multiplicidades sobrepostas junto a MembroRede; conector de ConclusaoTarefa atrás de Tarefa | **Corrigido.** Multiplicidades e papéis separados; R06 e R07 reroteados por fora de Tarefa; rótulo 0..* (R04) e legenda R05 afastados | [CL-02-C PNG](img/uml/m3-4p4/CL-02-C_8117-3327.png), R27 |
| 2 | UC-02-C: só o solicitante autorizado cancela; associações ligadas aos atores | **Corrigido.** Caso "Cancelar a própria solicitação pendente"; legenda "só o solicitante autorizado cancela a própria solicitação (RC-01)"; extremos das quatro associações nos braços dos atores | [UC-02-C PNG](img/uml/m3-4p4/UC-02-C_8118-3326.png), slide 9, R28 |
| 3 | SQ-02-C: distinguir 403 de 409; PENDENTE nas guardas | **Corrigido** em três lugares, detalhados abaixo da tabela | [SQ-02-C PNG](img/uml/m3-4p4/SQ-02-C_8119-3326.png), slide 11, R29 |
| 4 | DB-B-C: multiplicidades sobrepostas entre tarefa e conclusao_tarefa; FK física × cardinalidade efetiva | **Corrigido.** "1" e "0..1*" separados; nota "0..1 é a cardinalidade efetiva por ciclo (`uq_conclusao_ciclo`); a FK física sozinha permite 0..*"; MIG-01 rotulada "cardinalidade física; colunas anuláveis" | [DB-B-C PNG](img/uml/m3-4p4/DB-B-C_8120-3326.png), R30 |
| 5 | CL-G e DB-G: legibilidade e ampliação | **Corrigido.** Rótulos do CL-G-C sobrepostos corrigidos; o limite de 4096 px do PNG é contornado por formatos vetoriais, detalhados abaixo da tabela | §3 |
| 6 | Slide 15: FKs compostas com `rede_id` × FK simples para `usuario` | **Corrigido.** Duas linhas separadas; quadro "Escopo" e notas atualizados, detalhados abaixo da tabela | slide 15 |
| 7 | Reserva R29: legibilidade para defesa técnica | **Corrigido.** Imagem trocada por recorte 2x só da área do diagrama; área ampliada de 1720×700 para 1840×734; legenda com PENDENTE, 409 e 403 | R29 |

**Detalhes do achado 3 (SQ-02-C):**
- **Guardas:** `[PENDENTE e versão válida e autorizado e aceitar|recusar]`.
- **Operando 409:** `[autorizado e (não PENDENTE ou versão obsoleta)] → 409 com o estado atual`.
- **Novo operando 403:** `[não autorizado: sem vínculo vigente ou fora da rede] → 403, negado e auditado, sem expor a solicitação`.
- **Nota P-03:** a autorização é verificada antes da leitura.
- **Linhas de vida:** guardas e nota P-03 ganharam fundo, para as linhas de vida não atravessarem o texto. Os rótulos de aceitar() e recusar() saíram de cima das linhas de vida.
- **Propagação:** o slide 11 ganhou as mesmas guardas e um quarto operando, 403.

**Detalhes do achado 5 (CL-G-C e DB-G-C):**
- **CL-G-C:** os rótulos sobrepostos junto a MembroRede, a ConclusaoTarefa e aos títulos das faixas foram corrigidos.
- **Formatos vetoriais:** o PNG continua limitado a 4096 px pelo exportador. Por isso há SVG e, agora, PDF vetorial dos dois:
  - [CL-G-C PDF](img/uml/m3-4p4/CL-G-C_8121-3326.pdf);
  - [DB-G-C PDF](img/uml/m3-4p4/DB-G-C_8122-3326.pdf), página de 5500×3780 pt.
- **Legibilidade conferida:** no PNG nativo, o menor texto tem cerca de 11–12 px e é legível.

**Detalhes do achado 6 (slide 15):**
- **Linhas da MIG-01:**
  - `FK (rede_id, encerrada_por_membro_id*)`: composta, para `membro_rede`;
  - `FK encerrada_por_usuario_id* → usuario`: simples.
- **Quadro "Escopo":** "FKs compostas repetem rede_id (plantão, troca e membros). A nova FK para usuario é simples: usuario não pertence a uma rede."
- **Atualizados também:** nota de recorte, notas ocultas, roteiro, `TEXTOS_E_NOTAS.md`, pontos-chave e HTML privado.

## 3. Candidatos da entrega (Figma de trabalho, página `8117:3326`)

| ID | Versão | Sem. | Not. | Rel. | Card. | Con. | Sobr. | Cort. | Leg. | Fontes | Evid. | Resultado | Correções realizadas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CL-02-C `8117:3327` | Candidata 4P.4 (V1.1) | 3 papéis de MembroRede na troca; encerramento `[0..1]`; `cancelar()`, `invalidar(motivo)` | UML: classe com 3 compartimentos, associação sem navegação | R01–R07, R03a/b/c | Conferem com CL-02.md e MIG-01; respondente 0..1 | Sem conector atrás de classe | 0 | 0 | 1920 px; fontes ≥ 13 px | CL-02.md §4P.4; MIG-01 | PNG/SVG; R27; slide 10 | Corrigido | Achado 1; rótulo 0..* (R04) e legenda R05 afastados |
| UC-02-C `8118:3326` | Candidata 4P.4 | Cancelamento só pelo solicitante autorizado (RC-01); NT-02 como nota | Atores fora da fronteira; elipses; associação sem seta | 4 atores; 10 casos | — | Extremos nos braços dos atores | 0 | 0 | Boa | UC-02.md; RC-01; O-07 | PNG/SVG; slide 9; R28 | Corrigido | Achado 2 |
| SQ-02-C `8119:3326` | Candidata 4P.4 | Guardas com PENDENTE; 409 só para autorizado; 403 sem expor a solicitação | `alt` com 4 operandos; retorno tracejado | 6 participantes | — | Guardas e P-03 com fundo; rótulos fora das linhas de vida | 0 | 0 | Boa; 2x na R29 | SQ-02.md; RC-01, RC-02, DC-01; RNF01 | PNG/SVG; slide 11; R29 | Corrigido | Achado 3; P-03 sobre fundo; aceitar() e recusar() deslocados |
| DB-B-C `8120:3326` | V1.1 candidata | Recorte com 5 colunas e 2 FKs da MIG-01 | PK, FK, multiplicidades | FKs do recorte | Física × efetiva declaradas | Rótulo 0..* do histórico fora da linha | 0 | 0 | Boa | SQL V1.1; `estrutura_fisica_v1_1.json` | PNG/SVG; R30 | Corrigido | Achado 4; rótulo do histórico |
| CL-G-C `8121:3326` | Candidata 4P.4 | 16 classes e 18 associações; só a troca muda | UML | 18 | Conferem com CL-01, CL-02, CL-03 | Multiplicidades junto a MembroRede com fundo | 0 | 0 | PNG 4092 px; SVG e PDF vetoriais | CL-G.md; REVISAO §3.2 | PNG/SVG/PDF | Corrigido | Achado 5: multiplicidades R03a/b/c e R08, R11, R06 reposicionadas |
| DB-G-C `8122:3326` | V1.1 candidata | 81 relações | Tabelas por grupo | 81 FKs | Conforme V1.1 | Sem cruzamento sobre texto | 0 | 0 | PNG 4096 px; SVG e PDF | DB-G.md; SQL V1.1 | PNG/SVG/PDF | Aprovado | PDF vetorial acrescentado (achado 5) |
| EER-G-C `8122:3453` | V1.1 candidata | Visão geral V1.1 | Painéis | — | — | — | 0 | 0 | Boa | EER-G.md | PNG/SVG | Aprovado | — |
| CL-01-C `8126:3326` | Correção visual 4P.4 | Igual à M2 | UML | R01–R07 | Iguais à M2 | R02 reposicionada | 0 | 0 | Boa | CL-01.md | PNG/SVG | Corrigido | Corrige 7 sobreposições e 2 textos cortados do original (ver CL-01, §6) |
| CL-03-C `8127:3326` | Correção visual 4P.4 | Igual à M2 | UML | R01–R09 (R06 e R10 omitidas por contrato) | Iguais à M2 | Multiplicidades fora das linhas | 0 | 0 | Boa | CL-03.md | PNG/SVG | Corrigido | R07, R08 e R09 com multiplicidades fora dos conectores |
| DB-A-C `8129:3326` | Correção visual 4P.4 | Igual à M2 (SQL V1) | PK, FK | R01–R07 | Iguais à M2 | Rótulos nos vãos entre tabelas | 0 | 0 | Boa | SQL V1 | PNG/SVG | Corrigido | Multiplicidades R01–R04 fora dos cabeçalhos e campos |
| DB-C1-C `8129:3414` | Correção visual 4P.4 | Igual à M2 | PK, FK | FK01–FK05 | Iguais à M2 | Rótulos fora das linhas | 0 | 0 | Boa | SQL V1 | PNG/SVG | Corrigido | FK04 e FK05 já não atravessam 0..* e 0..1; FK01 e FK02 já não invadem tabelas |
| DB-C2-C `8129:3479` | Correção visual 4P.4 | Igual à M2 | PK, FK | R01–R05 | Iguais à M2 | Rótulos fora das linhas | 0 | 0 | Boa | SQL V1 | PNG/SVG | Corrigido | Multiplicidades de R03, R04 e R05 fora dos conectores |
| SQ-01-C `8134:3326` | Correção visual 4P.4 | Igual à M2 | `alt` aninhado | 5 participantes | — | Guardas e mensagens com fundo | 0 | 0 | Boa | SQ-01 (M2) | PNG/SVG | Corrigido | Linhas de vida já não atravessam guardas nem mensagens; M-05 fora das ativações |
| SQ-03-C `8135:3326` | Correção visual 4P.4 | Igual à M2 | `alt` | 4 participantes | — | Guardas com fundo | 0 | 0 | Boa | SQ-03 (M2) | PNG/SVG | Corrigido | Guardas já não são atravessadas pela linha de vida P-02 |
| UC-03-C `8136:3326` | Correção visual 4P.4 | Igual à M2 | UML | 5 atores; 12 casos | — | C15 termina na borda de U-33 | 0 | 0 | Boa | UC-03 (M2) | PNG/SVG | Corrigido | A associação C15 já não atravessa a elipse U-23 |

## 4. Complementação UML (Figma de trabalho, página `8092:3326`)

| ID | Versão | Sem. | Not. | Rel. | Card. | Con. | Sobr. | Cort. | Leg. | Fontes | Evid. | Resultado | Correções realizadas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MT-01 `8093:3326` | 4P.1 | PENDENTE → ACEITA, RECUSADA ou CANCELADA (4 motivos) | Máquina de estados UML; inicial e finais | Transições com guarda | — | OK | 0 | 0 | Boa | REVISAO §14.1, §15.2 | PNG/SVG; slide 12; R16 | Aprovado | — |
| MT-02 `8094:3326` | 4P.1 | PENDENTE → CONCLUIDA ou CANCELADA | Idem | Idem | — | OK | 0 | 0 | Boa | REVISAO §14.2, §15.3 | slide 12; R17 | Aprovado | — |
| MT-03 `8095:3326` | 4P.1 | AGENDADO; encerramento derivado (DC-01) | Idem | Idem | — | OK | 0 | 0 | Boa | REVISAO §14.3 | slide 12; R18 | Aprovado | — |
| MT-04 `8095:3364` | 4P.1 | PENDENTE → VALIDADO ou REJEITADO | Idem | Idem | — | OK | 0 | 0 | Boa | REVISAO §14.4 | slide 12; R19 | Aprovado | — |
| SQ-IDEM `8096:3326` | 4P.2 | Autorização → chave → estado e versão; ROLLBACK nas rejeições | `alt` A/B/C com C1/C2 aninhados | 7 participantes | — | Guardas com fundo | 0 | 0 | PNG 4096 px; SVG | REVISAO §14.6, §15.4, §16.1 | PNG/SVG; slide 12; R20 | Corrigido | A guarda C1 se sobrepunha à mensagem 11: mensagem e retorno descidos 22 px; guardas A, B, C, C1 e C2 com fundo |

## 5. Pranchas gerais (Figma protegido, somente leitura)

| ID | Versão | Sem. | Not. | Rel. | Card. | Con. | Sobr. | Cort. | Leg. | Fontes | Evid. | Resultado | Correções realizadas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AT-G `6431:3326` | M2 final | Jornada do cuidado | Atividade com partições | Fluxos | — | Fluxos cruzam partições (notação) | 0 | 0 | PNG 3800 px | REVISAO §3.4 | [PNG](img/uml/AT-G_6431-3326.png); slide 9 | Aprovado | — (a sinalização era a ponta de seta tocando o losango, falsa) |
| UC-G `6432:3326` | M2 final | 16 objetivos | UML | — | — | Associações cruzam áreas (notação) | 0 | 0 | Boa | REVISAO §3.1 | [PNG](img/uml/UC-G_6432-3326.png) | Aprovado | — |
| SQ-G `6433:3326` | M2 final | Fluxo integrado; replay e 409 fora | `alt` | — | — | OK | 0 | 0 | Boa | REVISAO §3.3 | [PNG](img/uml/SQ-G_6433-3326.png) | Aprovado | — (sinalização falsa: caixa do rótulo × seta) |
| CL-G `6434:3326` | M2 final (V1) | 16 classes | UML | 18 | — | 2 conectores sobre multiplicidades | 3 | 0 | Média | REVISAO §3.2 | [PNG](img/uml/CL-G_6434-3326.png) | Original c/ defeito → CL-G-C | Corrigido no candidato |
| DB-G `6435:3326` | M2 final (V1) | Visão seletiva | Tabelas por grupo | 79 | V1 | Linhas cruzam fundos de grupo (notação) | 0 | 0 | PNG 4096 px; SVG | DB-G.md | [PNG](img/uml/DB-G_6435-3326.png) | Aprovado | Superado como candidato por DB-G-C (V1.1) |
| EER-G `6438:3326` | M2 final (V1) | Visão geral | Painéis | — | — | — | 0 | 0 | Boa | EER-G.md | [PNG](img/uml/EER-G_6438-3326.png) | Aprovado | — |

## 6. Artefatos da M2 (Figma protegido, somente leitura)

| ID | Sem. | Not. | Rel./Card. | Con. | Sobr. | Cort. | Leg. | Evid. | Resultado | Correção |
|---|---|---|---|---|---|---|---|---|---|---|
| UC-01 `6250:3484` | Conforme UC-01 | UML | — | Associações cruzam a fronteira (notação) | 0 | 0 | Boa | [PNG](img/uml/m2/UC-01_6250-3484.png) | Aprovado | — |
| CL-01 `6255:3484` | Conforme | UML | R01–R07 | R02 sobre multiplicidade | 7 (multiplicidades e papéis sobre atributos) | 2 (operação de PessoaIdosa; `desvinculadoEm` de MembroRede) | Média | [PNG](img/uml/m2/CL-01_6255-3484.png) | Original c/ defeito → CL-01-C | Candidato |
| SQ-01 `6257:3484` | Conforme | `alt` aninhado | — | Linhas de vida atravessam guardas e mensagens | 0 | 0 | Média | [PNG](img/uml/m2/SQ-01_6257-3484.png) | Original c/ defeito → SQ-01-C | Candidato |
| DB-A `6259:3484` | Conforme SQL V1 | PK, FK | R01–R07 | — | 2 (multiplicidades sobre cabeçalhos) | 0 | Boa | [PNG](img/uml/m2/DB-A_6259-3484.png) | Original c/ defeito → DB-A-C | Candidato |
| EER-A `6238:3578` | Workbench V1 | EER nativo | — | — | 0 | 0 | Use o SVG | [PNG](img/uml/m2/EER-A_6238-3578.png) | Aprovado c/ ressalva | — |
| UC-02 `6262:3484` | Conforme M2 | UML | — | Associações tocam as elipses | 0 | 0 | Boa | [PNG](img/uml/m2/UC-02_6262-3484.png) | Aprovado | Regras novas no UC-02-C |
| CL-02 `6263:3484` | Conforme M2 | UML | — | Conectores sobre papéis e multiplicidades | 4 | 0 | Média | [PNG](img/uml/m2/CL-02_6263-3484.png) | Original c/ defeito → CL-02-C | Superado |
| SQ-02 `6265:3484` | Conforme M2 | `alt` | — | Linhas de vida sobre guardas | 1 | 4 (M-01, M-02, «create», guarda) | Média | [PNG](img/uml/m2/SQ-02_6265-3484.png) | Original c/ defeito → SQ-02-C | Superado |
| DB-B `6266:3484` | Conforme SQL V1 | PK, FK | — | FK do histórico sobre 0..* | 1 (tarefa × conclusão) | 0 | Boa | [PNG](img/uml/m2/DB-B_6266-3484.png) | Original c/ defeito → DB-B-C | Superado |
| EER-B `6268:3484` | Workbench V1 | EER nativo | — | — | 0 | 0 | Use o SVG | [PNG](img/uml/m2/EER-B_6268-3484.png) | Aprovado c/ ressalva | — |
| UC-03 `6270:3484` | Conforme | UML | — | C15 atravessa a elipse U-23 | 0 | 0 | Boa | [PNG](img/uml/m2/UC-03_6270-3484.png) | Original c/ defeito → UC-03-C | Candidato |
| CL-03 `6272:3484` | Conforme | UML | R01–R09 | R07, R08 e R09 atravessam multiplicidades | 0 | 0 | Boa | [PNG](img/uml/m2/CL-03_6272-3484.png) | Original c/ defeito → CL-03-C | Candidato |
| SQ-03 `6273:3484` | Conforme | `alt` | — | P-02 atravessa as guardas | 0 | 0 | Boa | [PNG](img/uml/m2/SQ-03_6273-3484.png) | Original c/ defeito → SQ-03-C | Candidato |
| DB-C1 `6275:3484` | Conforme SQL V1 | PK, FK | FK01–FK05 | FK04 e FK05 atravessam multiplicidades | 0 | 0 | Boa | [PNG](img/uml/m2/DB-C1_6275-3484.png) | Original c/ defeito → DB-C1-C | Candidato |
| DB-C2 `6276:3484` | Conforme SQL V1 | PK, FK | R01–R05 | R03, R04 e R05 atravessam multiplicidades | 0 | 0 | Boa | [PNG](img/uml/m2/DB-C2_6276-3484.png) | Original c/ defeito → DB-C2-C | Candidato |
| EER-C1 `6278:3484` | Workbench V1 | EER nativo | — | — | 0 | 0 | Use o SVG | [PNG](img/uml/m2/EER-C1_6278-3484.png) | Aprovado c/ ressalva | — |
| EER-C2 `6278:3565` | Workbench V1 | EER nativo | — | — | 0 | 0 | Use o SVG | [PNG](img/uml/m2/EER-C2_6278-3565.png) | Aprovado c/ ressalva | — |
| DB-D `6287:3485` | Conforme SQL V1 | PK, FK | — | OK | 0 | 0 | Boa | [PNG](img/uml/m2/DB-D_6287-3485.png) | Aprovado | — |
| EER-D `6288:3484` | Workbench V1 | EER nativo | — | — | 0 | 0 | Use o SVG | [PNG](img/uml/m2/EER-D_6288-3484.png) | Aprovado c/ ressalva | — |

As colunas versão, fontes e correções valem para todo o grupo:
- **Versão:** M2 final, preservada.
- **Fontes:** especificações em `docs/uml/especificacao-para-figma/` e SQL V1, conferidas nas seções 3 e 5 da REVISAO.

## 7. EER nativos do MySQL Workbench

| Conjunto | Versão | Sem. | Not. | Rel./Card. | Con. | Sobr. | Cort. | Leg. | Fontes | Evid. | Resultado | Correções |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Seis vistas V1 (`entrega/sql-eer/diagrama_*`) | V1 histórica | 34/79; cardinalidades 79/79 (REVISAO §5) | Pé de galinha nativo | Conforme `.mwb` | Roteamento automático; cruzamentos na vista geral (densa) | 0 | 0 | Vista geral em PNG com 3351 px pouco legível; use o SVG | `.mwb` V1; SQL V1 | PNG/SVG | Aprovado c/ ressalva | — (alterar exigiria mudar o `.mwb`; os cruzamentos não são defeito semântico) |
| Seis vistas V1.1 (`v1-1-candidata-mig01/diagramas/`) | V1.1 candidata | 34/81; cardinalidades 81/81 | Idem | Conforme `.mwb` V1.1 | Layout da V1 preservado; só `solicitacao_troca_plantao` cresce | 0 | 0 | Idem | README da V1.1 | PNG/SVG; R21–R26; slide 13 | Aprovado c/ ressalva | — |

## 8. Recortes da apresentação

| Slide | Diagrama | Resultado | Correções nesta rodada |
|---|---|---|---|
| 9 `18:2` | AT-G (panorama) e recorte do UC-02-C | Corrigido | Imagem do UC-02-C trocada pela versão do achado 2, renderizada em 2x |
| 10 `18:31` | Recorte nativo do CL-02-C | Aprovado | — |
| 11 `18:54` | Recorte nativo do SQ-02-C | Corrigido | Guardas com PENDENTE; 409 só para autorizado; operando 403; título "(409 · 403)"; fundo sob M-07 e M-08; notas ocultas |
| 12 `37:6` | MT-01 a MT-04 e SQ-IDEM | Corrigido | Miniatura da SQ-IDEM atualizada |
| 13 `13:111` | EER V1.1 (miniatura) | Aprovado | — (completo na R21) |
| 14, 16, 17, 18 | Recortes nativos A, C1, C2, D | Aprovado | — |
| 15 `13:192` | Recorte nativo B (V1.1) | Corrigido | Achado 6 |
| R20 `37:70` | SQ-IDEM | Corrigido | Imagem atualizada |
| R27–R30 | CL-02-C, UC-02-C, SQ-02-C, DB-B-C | Corrigido | Recortes 2x das versões corrigidas; R29 ampliada (achado 7); legendas da R28 e da R29 |
| R16–R19, R21–R26, R01, R31 | MTs, EER V1.1, EER V1, validação | Aprovado | — |

## 9. Propagação

**Alterado:**
- exportações em `img/uml/m3-4p4/` e `img/uml/m3-4p/SQ-IDEM_*`;
- apresentação `Zd6KzeEU816Hubpjvr9nX3`: slides 9, 11, 12 e 15; reserva R20, R27–R30;
- renderizações do acervo (`acervo/01-apresentacoes/m3-final-4p4/`) e `TEXTOS_E_NOTAS.md`;
- roteiro `acervo/05-roteiros/ROTEIRO_HENRIQUE_M3_FINAL.md`;
- especificações SQ-02.md e UC-02.md;
- `projeto.md`: SQ-02, UC-02 e avisos de correção visual;
- manifesto, `SHA256SUMS` e catálogos do acervo.

**Privado, não versionado:**
- notas, com backup `notas_m3_final_v2_pre_auditoria_2026-11-30.json`;
- pontos-chave;
- HTML de ensaio, regenerado com backup `ENSAIO_HENRIQUE_M3_v2_2026-11-30.html`.

**Não alterado:**
- originais protegidos;
- `main`;
- aplicação;
- SQL e Workbench, sem defeito comprovado nesta auditoria;
- histórico da apresentação, nas páginas `36:2` e `36:940`.

## 10. Limitações

- **Originais protegidos:** os defeitos visuais continuam lá, por regra. A entrega candidata aponta para os candidatos `-C`.
- **Análise geométrica:** é heurística, porque estima a largura do texto. Cada sinalização foi confirmada ou descartada em recorte, e só os defeitos visíveis foram tratados.
- **Correção semântica:** foi reconferida contra as fontes citadas, sem nova verificação física. Os testes da V1.1 são os da Rodada 4P.3.
- **EER nativos:** a densidade da vista geral é inerente ao layout automático do Workbench. A leitura detalhada depende do SVG.
- **Aprovações pendentes:** tudo continua candidato. Faltam aprovação coletiva, teste humano do protótipo e validação da cliente.
