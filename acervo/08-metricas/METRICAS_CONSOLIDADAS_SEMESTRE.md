<!-- Versão sanitizada para o repositório público: sem dados brutos, sem token, sem caminhos locais. -->

# Métricas consolidadas do semestre — Rede de Apoio (GitLab `projeto6`)

> **Missão:** M3-FINAL-01 · **Coleta:** 29/11/2026, 15:34 (America/Porto_Velho, UTC−4), somente GET autenticado na API REST v4 do projeto 492, com paginação completa. O token não foi exibido nem gravado.
> **Dados brutos:** mantidos fora do repositório público, com acesso restrito; **não publicados**. **Dados calculados:** `METRICAS_CONSOLIDADAS_SEMESTRE.json`.
> **Fuso:** todas as datas e semanas ISO foram normalizadas para America/Porto_Velho (UTC−4, sem horário de verão).

## 1. População e recorte

| Item | Resultado |
|---|---|
| Milestones reais (de grupo, `group_id` 638) | **Milestone 1** (id 33, 21/07–15/09/2026) · **Milestone 2** (id 34, 16/09–20/10) · **Milestone 3 (Final)** (id 35, 21/10–08/12). As três estão `active`; o projeto não tem milestones próprias |
| Issues do projeto | **190** (#21–#278, com lacunas), todas vinculadas a uma milestone: M1 70 · M2 96 · M3 24 |
| Issues sem milestone | 0 |
| Issues transferidas entre milestones | 0 (nenhuma issue tem mais de um evento de milestone), portanto sem risco de dupla contagem |
| Estado nativo atual | **190 abertas, 0 fechadas** |
| Eventos de estado nativos | 2, ambos na #34 (M1): fechada em 09/09/2026 14:31:33 e reaberta 9 segundos depois |
| Recorte temporal | 1ª issue criada em 25/08/2026 19:45 · 1º `Doing` em 31/08 22:00 · último evento em 29/11/2026 15:01 · coleta às 15:34 |
| Merge requests | 1 (`Edit README.md`, aberto), não relacionado ao fluxo do quadro |

**Movimentação durante esta missão:** às 15:01 de 29/11, antes desta coleta e sem participação do agente, a #274 recebeu `workflow::Closed` (saiu de `Doing`) e a #275 entrou em `Doing`. Por isso os números da M3 diferem da coleta das 14:53 (19 → 20 com label `Closed`; o WIP continua 1, agora com a #275).

## 2. Definições usadas (fontes acadêmicas)

| Métrica | Definição oficial | Fonte | Aplicação |
|---|---|---|---|
| Throughput | Issues **fechadas de fato** por semana; "é esse fechamento — não a label — que deve ser usado" | R67 §6; oficina de Kanban (R70) §5 | Oficial: fechamento nativo |
| Lead Time | Data de criação → fechamento | R70 §5 | Oficial: fechamento nativo |
| Cycle Time | Entrada em `workflow::Doing` → fechamento | R70 §5 | Oficial: fechamento nativo |
| WIP | Issues com `workflow::Doing` num dado momento | R67 §6 ("Doing — conta para o WIP"); R70 §5 | Série temporal de eventos de label |

Quatro marcos diferentes, que **não** se confundem:

1. **Fechamento nativo** (estado `closed` no GitLab): o único válido para as métricas oficiais. Houve um único evento (#34, fechada e reaberta 9 s depois); hoje nenhuma issue está fechada e não há fechamento definitivo.
2. **Label `workflow::Closed`**: "o item foi concluído e aceito pela equipe" (R67 §6). Usada aqui só como **indicador operacional do quadro**, sempre identificado como tal.
3. **Aceite da equipe**: registrado pela label e, na M2, pelo aceite operacional do PR #137 (GitHub, não mesclado).
4. **Validação acadêmica**: monitoria ou avaliação. O fechamento nativo deve ocorrer só depois dela (R67 §6).

## 3. Métricas oficiais (fechamento nativo)

| Milestone | Issues | Fechadas atualmente (definitivas) | Throughput oficial | Lead Time oficial | Cycle Time oficial |
|---|---:|---:|---|---|---|
| M1 | 70 | 0 | 0 por semana | indisponível | indisponível |
| M2 | 96 | 0 | 0 por semana | indisponível | indisponível |
| M3 | 24 | 0 | 0 por semana | indisponível | indisponível |
| **Semestre** | **190** | **0** | **0** | **indisponível** | **indisponível** |

Lead Time e Cycle Time **não são zero**: são indisponíveis, porque não existe data de fechamento. O Throughput oficial é zero porque não há fechamento definitivo (o único evento, na #34 da M1, foi revertido; a regra de não contar reabertura é convenção operacional da equipe, ver §9.1), o que, isoladamente, **não prova irregularidade**: as Diretrizes mandam fechar só após validação.

## 4. Indicadores operacionais do quadro (label `workflow::Closed`)

Mesma metodologia nas três milestones. Para cada issue que hoje tem `workflow::Closed`, a conclusão é o **último** evento de adição dessa label. O início é o **primeiro** `workflow::Doing` anterior à conclusão. Semana: ISO, em UTC−4.

| Indicador | M1 | M2 | M3 (até 29/11) | Semestre |
|---|---|---|---|---|
| Issues cadastradas | 70 | 96 | 24 | **190** |
| Com label `Closed` | 70 | 96 | 20 | **186** |
| Em `Doing` agora | 0 | 0 | 1 (#275) | **1** |
| Só `Backlog` agora | 0 | 0 | 3 (#276–#278) | 3 |
| **Lead Time** (criação → `Closed`): mediana | **14,6 d** | **3,2 d** | **8,3 d** | **5,2 d** |
| Lead Time: média · p25–p75 · máx. | 12,7 d · 7,7–15,8 d · 16,9 d | 3,6 d · 2,8–4,8 d · 6,1 d | 9,4 d · 5,9–13,7 d · 17,7 d | 7,6 d · 3,1–13,8 d · 17,7 d |
| Denominador do Lead Time | 70/70 | 96/96 | 20/24 | 186/190 |
| **Cycle Time** (`Doing` → `Closed`): mediana | **2,3 h** | **1,1 h** | **28,5 h (1,2 d)** | **1,7 h** |
| Cycle Time: média · p25–p75 · máx. | 10,4 h · 1,4–5,4 h · 167 h | 3,9 h · 0,7–3,3 h · 53 h | 61,4 h · 24–77 h · 383 h | 14,1 h · 0,8–12,2 h · 383 h |
| Denominador do Cycle Time (elegíveis / com label `Closed`) | **38/70** | **80/96** | 20/20 | **138/186** (população total: 190) |
| Issues que foram a `Closed` sem passar por `Doing` | 32 | 16 | 0 | 48 |
| **Throughput do quadro** (por semana) | S36: 16 · S37: 54 | S42: 87 · S43: 9 | S46: 3 · S47: 9 · S48: 8 | ver série |
| WIP médio ponderado no tempo (janela da milestone) | 0,29 | 0,37 | 1,29 | **0,90** (31/08 → coleta) |
| **WIP máximo** | 4 | 4 | 5 | **5** |
| WIP no fim da janela | 0 | 0 | 1 | **1 (atual)** |

**Série semanal do semestre (label `Closed`, UTC−4):** S36 16 · S37 54 · S38–S41 0 · S42 87 · S43 9 · S44–S45 0 · S46 3 · S47 9 · S48 8 (parcial) = 186.

**Criação de issues por semana:** S35 66 · S36 3 · S37 1 · S42 96 · S46 24. As issues de cada milestone foram cadastradas em lote, no início do ciclo.

**WIP máximo diário por semana:** S36 4 · S37 4 · S38–S41 0 · S42 4 · S43 3 · S44–S45 0 · S46 5 · S47 5 · S48 3. O máximo do semestre (5) foi atingido pela primeira vez em 12/11/2026 às 19:16. A oficina sugere, para um grupo de quatro, um teto de 4 a 6 itens em `Doing`; o WIP nunca passou de 5 (abaixo do teto de 6) e só superou 4 em S46–S47.

### Consolidação correta

- Os valores do semestre foram calculados sobre a **população inteira** (186 issues para o Lead Time e 138 para o Cycle Time), **não** como média das três milestones.
- O WIP é uma **série temporal única**: não é a soma dos WIPs das milestones, que não se sobrepõem no tempo.
- O Cycle Time da M1 cobre 38/70 issues, e o da M2 cobre 80/96. As outras foram de `Opened` direto para `Closed`, sem evento de `Doing`, e **não** foram tratadas como Cycle Time zero.

## 5. Comparação com as métricas apresentadas antes

| Milestone | Apresentado | Recalculado agora | Situação |
|---|---|---|---|
| M1 (slide S09, Figma `6023:1166`) | 70 issues; Lead Time mediano de 15 d; Cycle Time mediano de 2 h (38/70); Throughput S36 16 e S37 54; "retorno 1% ≈ 1 de 70" | 70; 14,6 d; 2,3 h (38/70); 16/54 | **Confere**. O "retorno" corresponde a uma remoção da label `Closed` (#51); houve também a #34, fechada e reaberta em 9 s |
| M2 (slide 18, `6330:3456`) | 96 issues; Lead Time mediano de 3 d; Cycle Time mediano de 1 h; Throughput S42 77 e S43 19 | 96; 3,2 d; 1,1 h; **S42 87 e S43 9** | **Diverge no Throughput.** O slide usou semanas em **UTC**: as 10 conclusões de 18/10, entre 20:00 e 23:59 locais, caem na S43 em UTC. Em UTC, o recálculo reproduz 77/19. Além disso, o slide chamou de "concluídas" issues que só tinham a label |
| M3 (slide 13, `6:83`; coleta de 28/11) | 24 issues; 19 com `Closed`; Throughput 0; WIP 1; máximo 5; Lead/Cycle Time indisponíveis | 24; **20** com `Closed`; Throughput 0; WIP 1 (agora #275); máximo 5 | Atualizado pela movimentação de 29/11 às 15:01 |

**Divergência metodológica entre milestones:** a M1 e a M2 apresentaram as medianas do quadro (pela label), sem as chamar de oficiais; a M3 adotou a regra oficial do fechamento nativo. Para a apresentação final, a proposta é mostrar **os dois níveis lado a lado**: oficial (fechamento nativo, 0) e operacional (label), com a legenda explícita.

## 6. Contribuição registrada (agregada)

| Milestone | Autores das issues | Assignees | Quem moveu para `Doing`/`Closed` |
|---|---|---|---|
| M1 | Kauã 19 · David 18 · Ruan 17 · Henrique 16 | Kauã 20 · David 17 · Ruan 17 · Henrique 16 | Ruan 30 · Kauã 28 · David 26 · Henrique 26 |
| M2 | Kauã 96 | 24 por integrante | 44 eventos por integrante |
| M3 | Kauã 24 | David 6 · Henrique 6 · Ruan 6 · Kauã 1 · sem assignee 5 | David 12 · Henrique 12 · Ruan 12 · Kauã 5 |

**Ponto de atenção (fato, não juízo):** as Diretrizes dizem que "cada integrante é responsável por criar e movimentar suas próprias tarefas; não é permitido que apenas uma pessoa crie e mova todas as tarefas do grupo" (R67 §4). Na M2 e na M3, **todas as issues foram criadas por uma única conta**, embora a movimentação esteja distribuída. A equipe deve decidir como tratar isso na fala; não deve ser omitido se for perguntado.

## 7. Limitações

1. Nenhum fechamento definitivo: houve um único fechamento nativo (#34, M1, em 09/09/2026 14:31:33), revertido 9 segundos depois, e hoje nenhuma issue está fechada. Por isso as métricas oficiais de tempo estão indisponíveis no semestre inteiro (ver §9).
2. Os indicadores pela label são operacionais: medem o aceite da equipe, não a validação.
3. Na M1 e na M2, 48 issues não têm evento de `Doing` (Cycle Time parcial).
4. As issues foram criadas em lote. O Lead Time mede o tempo em fila desde o cadastro, não desde a necessidade real.
5. A janela de WIP da M1 começa em 21/07 (início da milestone), mas o primeiro `Doing` é de 31/08, o que reduz a média; o máximo não é afetado.
6. A M3 está em andamento (vai até 08/12), então os números dela são parciais.
7. O WIP atual foi medido na coleta; pode mudar antes da apresentação.

## 8. Visualizações propostas (dados prontos no JSON)

| Gráfico | Dados | Leitura em 3 s |
|---|---|---|
| **Linha do semestre:** colunas semanais de conclusões no quadro (S35–S48), com faixas M1/M2/M3 e marcos de monitoria e apresentação (15/09, 20/10, 01/12, 08/12) | `semestre.quadro_label.throughput_semanal` | "Entregas em ondas, concentradas antes de cada milestone" |
| **Três cartões por milestone:** issues · com `Closed` · Lead Time mediano · Cycle Time mediano | `por_milestone.*` | Comparação direta |
| **Faixa "oficial × quadro":** dois blocos lado a lado — Fechamento nativo: 0 · Label `Closed`: 186/190 | `fechadas_nativamente`, `com_label_closed` | Distinção acadêmica correta |
| **WIP no tempo:** área em degraus com o máximo diário (S36–S48) e a faixa de referência de 4–6 | `wip.maximo_diario` | "WIP máximo 5, abaixo do teto de 6 sugerido" |
| **Síntese das 4 métricas:** quatro indicadores com valor do semestre e legenda de origem | `semestre` + `wip` | Requisito R67 §2 atendido visualmente |

## 9. Correções da revisão (M3-FINAL-02, 29/11/2026) — prevalecem sobre as seções anteriores

Os dados brutos de 29/11, 15:34 foram revisados sem nova coleta.

### 9.1 Fechamento nativo: cinco grandezas distintas

| Grandeza | Valor | Evidência |
|---|---:|---|
| Issues fechadas atualmente (estado `closed`) | **0** de 190 | campo `state` / `closed_at` |
| Eventos históricos de fechamento nativo | **1** | #34 (M1), `closed` em 09/09/2026 14:31:33 (UTC−4) |
| Fechamentos posteriormente revertidos | **1** | a mesma #34, `reopened` 9 s depois (14:31:42), pelo mesmo usuário |
| Fechamentos definitivos elegíveis para cálculo | **0** | — |
| Conclusões pelo quadro (label `workflow::Closed`) | **186** de 190 | eventos de label |

**Correção de redação:** a frase "nenhuma issue jamais foi fechada" está **errada**. O correto é: *houve um fechamento nativo (#34), revertido 9 segundos depois; nenhuma issue está fechada e não há fechamento definitivo*.

**Convenção para reabertura** (as fontes não definem o caso; R67 §6 e R70 §5 só dizem "issues fechadas"):

1. O Throughput oficial conta só fechamentos **vigentes**; um fechamento revertido não conta, para não registrar como entregue um trabalho reaberto.
2. Lead Time e Cycle Time oficiais usam o **último** fechamento vigente. Nenhum existe, por isso continuam indisponíveis.
3. Nas conclusões pelo quadro, a #34 conta **uma vez**, na data da última adição de `workflow::Closed` (09/09, 15:57), igual às demais.

Por essa convenção, o Throughput oficial do semestre continua 0 e o fechamento da #34 aparece só como evento histórico.

### 9.2 Indicadores auxiliares (pelo quadro), confirmados

- **Issues e conclusões:**

| | Issues | Com label `Closed` |
|---|---:|---:|
| M1 | 70 | 70 |
| M2 | 96 | 96 |
| M3 | 24 | 20 |
| Semestre | 190 | 186 |

- **Denominadores:** Lead Time auxiliar sobre 186 issues; Cycle Time auxiliar sobre 138. As 48 issues sem passagem registrada por `Doing` (M1: 32; M2: 16) não recebem duração.
- **Não confundir:** as 186 conclusões pelo quadro não são 186 fechamentos nativos.

### 9.3 Fuso (reconferido)

As 10 issues da M2 que mudam de semana são #170, #190, #191, #192, #193, #206, #207, #232, #233 e #234. Todas receberam `Closed` no domingo, 18/10, entre 20:13 e 23:21 em UTC−4, o que já é segunda-feira, 19/10, em UTC. Por isso a M2 mostrou 77/19 (UTC) contra 87/9 (UTC−4).

Na M1 e na M3 nenhuma conclusão muda de semana com o fuso. **Convenção única:** America/Porto_Velho (UTC−4) para todas as milestones.

### 9.4 WIP: interpretação corrigida

A oficina (R70, slides, Parte 4) diz: "Ponto de partida para um grupo da FS-I: **1 a 2 itens por integrante** em Doing. **Grupo de 4 → limite entre 4 e 6**." É uma sugestão de **teto**, não uma faixa onde o WIP deveria estar.

- O máximo observado foi **5**, abaixo do teto mais alto sugerido (6) e acima do mais baixo (4), só nas semanas S46 e S47 (M3).
- Na maior parte do semestre o WIP ficou **abaixo de 4**: média ponderada de 0,9 e várias semanas com 0.
- **Correção de redação:** a frase "o WIP ficou sempre dentro da faixa 4–6" está **errada**. O correto é: *o WIP nunca passou de 5, abaixo do teto sugerido de 4 a 6 itens para um grupo de quatro, exceto por ter superado 4 em S46–S47*.

### 9.5 Zero × ausência de dados nos gráficos

- **Semanas S38–S41 e S44–S45:** zero conclusões (dado real, sem evento).
- **S35:** zero conclusões (houve só cadastro).
- **S48:** parcial, até 29/11 às 15:34.
- **S49 em diante:** sem dados (posterior à coleta); não aparece no gráfico.
- **WIP antes de 31/08:** zero por ausência de qualquer `Doing` (o primeiro evento é de 31/08).
