# Roteiro da apresentação final — M3

**Projeto:** Rede de Apoio a Cuidadores de Idosos · **Disciplina:** Fábrica de Software I — IFRO
**Equipe:** David, Ruan, Henrique e Kauã Fernandes
**Versão:** roteiro preliminar, 2026-11-28 (Rodada 4H.1)

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIA L29.** Este arquivo é um **roteiro**, não a apresentação. Os slides definitivos ainda não foram produzidos. Controle: [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).

## Exigências oficiais consideradas

Fontes registradas em [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md):

- **Foco e duração:** FS I, M3 — "Modelagem do banco de dados", em **10 a 15 minutos** (Diretrizes GERAIS §8.3; RFP §4).
- **Itens comuns obrigatórios:** descrição do produto, equipe, métricas do processo, dificuldades encontradas e aprendizagem com o processo (Diretrizes GERAIS §8).
- **Monitoria 3** (01/12/2026, calendário ainda não definitivo): as correções apontadas são obrigatórias para a apresentação (Diretrizes GERAIS §3).

## Restrições

- Não apresentar o aplicativo como implementado, homologado ou funcionando: a FS I não tem codificação (RFP §4), e esta documentação não avaliou código.
- As seis "vistas" do Workbench são **diagramas do modelo**; o SQL não tem `CREATE VIEW`.
- Nenhum diagrama novo é criado. Os visuais vêm dos artefatos já versionados.
- Resultados sem comprovação (métricas, avaliação da cliente, homologação) aparecem com seu ID de pendência.

## Plano de tempo

| Slide | Tema | Tempo |
|---:|---|---:|
| 1 | Capa, equipe e objetivo | 0:45 |
| 2 | Problema e contexto | 1:00 |
| 3 | Requisitos que orientaram a modelagem | 1:00 |
| 4 | Visão geral da arquitetura dos dados | 1:15 |
| 5 | Modelo lógico e entidades principais | 1:30 |
| 6 | Modelo EER e relacionamentos | 1:30 |
| 7 | Chaves primárias, estrangeiras e integridade | 1:30 |
| 8 | Cardinalidades e decisões de modelagem | 1:15 |
| 9 | Requisitos, UML e banco | 1:00 |
| 10 | Processo Kanban e métricas | 1:00 |
| 11 | Dificuldades, decisões e aprendizados | 1:00 |
| 12 | Conclusão | 0:30 |
| | **Total** | **13:15** |

Os slides 4 a 8 (o banco de dados) somam 7 minutos, mais da metade do tempo.

## Slides

### Slide 1 — Rede de Apoio a Cuidadores de Idosos

| Campo | Conteúdo |
|---|---|
| Mensagem principal | Apresentação final da M3 da FS I, com foco na modelagem do banco de dados |
| Conteúdo | Nome do projeto; disciplina; equipe (David, Ruan, Henrique e Kauã Fernandes); cliente Giulia; objetivo da M3 |
| Fonte | [README](README.md#identificação); RFP §4 (R69) |
| Visual | Capa com identidade visual do projeto |
| Tempo | 0:45 |
| Apresentador | A definir |
| Estado | BASE DOCUMENTADA |

### Slide 2 — Problema e contexto

| Campo | Conteúdo |
|---|---|
| Mensagem principal | Cuidadores que revezam plantões perdem informação entre as trocas |
| Conteúdo | Contexto da RFP (medicação, sintomas, recomendações); objetivo inicial: centralizar agenda de plantões, diário de cuidados e histórico de saúde. A RFP é ponto de partida, não regra de negócio |
| Fonte | RFP §1–3 (R69); [capítulos 1–2](projeto.md#1-resumo-do-projeto) |
| Visual | Texto curto e esquema simples do revezamento, sem diagrama novo |
| Tempo | 1:00 |
| Apresentador | A definir |
| Estado | BASE DOCUMENTADA |

### Slide 3 — Requisitos que orientaram a modelagem

| Campo | Conteúdo |
|---|---|
| Mensagem principal | O banco nasce dos requisitos e das regras de negócio documentados |
| Conteúdo | 30 RF, 3 RNF e 36 US com critérios aprovados (P01/#73). Regras com efeito no modelo: um único Familiar Principal ativo (RN-001); papéis acumuláveis (RN-002); Plantonista Atual temporário (RN-003); registros imutáveis e correção versionada (RN-005, RN-006, RNF02); auditoria (RNF03); Pessoa Idosa somente leitura (RN-009) |
| Fonte | [Capítulos 4 e 11–13](projeto.md#4-concepção-do-sistema) |
| Visual | Tabela-resumo das regras |
| Tempo | 1:00 |
| Apresentador | A definir |
| Estado | BASE DOCUMENTADA (ressalvas Q01–Q09 e priorização D8 em aberto: L09, L10) |

### Slide 4 — Visão geral da arquitetura dos dados

| Campo | Conteúdo |
|---|---|
| Mensagem principal | Um modelo físico MySQL único, com 34 tabelas e 79 chaves estrangeiras |
| Conteúdo | SQL consolidado (fontes `001`, `003`, `004` e `005`); modelo Workbench com 6 diagramas (Geral e 5 temáticos), que **não** são `CREATE VIEW`; validação estrutural em MySQL 8.4.11 descartável (2026-10-13) |
| Fonte | [Seções 16.1–16.2](projeto.md#161-modelo-físico) |
| Visual | `entrega/sql-eer/diagrama_geral.png` (existente) |
| Tempo | 1:15 |
| Apresentador | A definir |
| Estado | BASE DOCUMENTADA |

### Slide 5 — Modelo lógico e entidades principais

| Campo | Conteúdo |
|---|---|
| Mensagem principal | As entidades centrais giram em torno da rede de cuidado da Pessoa Idosa |
| Conteúdo | Recorte DB-G de 17 tabelas em 4 grupos: Identidade e Rede; Plantões e Tarefas; Medicação e Programação; Registro e Auditoria. O DB-G é seletivo e não substitui o modelo físico |
| Fonte | [Seções 16.3 e 22.8.2](projeto.md#163-modelo-lógico) |
| Visual | Diagramas temáticos do Workbench (`diagrama_identidade_rede.png` e outros, existentes). A prancha DB-G está só no Figma, sem exportação versionada (L32) |
| Tempo | 1:30 |
| Apresentador | A definir |
| Estado | BASE DOCUMENTADA |

### Slide 6 — Modelo EER e relacionamentos

| Campo | Conteúdo |
|---|---|
| Mensagem principal | Os relacionamentos ligam todos os domínios ao contexto comum da rede |
| Conteúdo | Diagramas temáticos e suas contagens: Identidade e rede 10/14; Agenda e tarefas 11/30; Medicação 10/22; Diário e consultas 11/25; Suporte técnico 10/20. Quatro tabelas de contexto comum aparecem em todos |
| Fonte | [Seção 16.2](projeto.md#162-modelo-eer-editável) |
| Visual | Um ou dois diagramas temáticos existentes, com zoom |
| Tempo | 1:30 |
| Apresentador | A definir |
| Estado | BASE DOCUMENTADA |

### Slide 7 — Chaves primárias, estrangeiras e integridade

| Campo | Conteúdo |
|---|---|
| Mensagem principal | A integridade referencial é garantida pela estrutura do banco |
| Conteúdo | 34 PK, 79 FK, 50 CHECK e 44 UNIQUE; FKs compostas, como as da troca de plantão (`rede_id`, `*_membro_id`); 8 casos negativos estruturais aprovados com rollback. A validação é **estrutural**, não de comportamento da aplicação |
| Fonte | [Seção 16.1](projeto.md#161-modelo-físico); [nota de FKs compostas, seção 22.7](projeto.md#227-matriz-de-classes-e-conceitos) |
| Visual | Tabela de contagens e um exemplo de FK composta |
| Tempo | 1:30 |
| Apresentador | A definir |
| Estado | BASE DOCUMENTADA |

### Slide 8 — Cardinalidades e decisões de modelagem

| Campo | Conteúdo |
|---|---|
| Mensagem principal | As cardinalidades refletem decisões de negócio documentadas |
| Conteúdo | Pessoa Idosa [1] — [0..1] Rede de Cuidado (uma rede por perfil, V1); origem exclusiva da ocorrência programada (tarefa XOR horário); no máximo uma administração por ocorrência (DB-021); correções tipadas por domínio (DB-008); revisão das 79 FKs no Workbench (2026-10-16) |
| Fonte | [Seções 16.2 e 22.7](projeto.md#162-modelo-eer-editável); [capítulo 21](projeto.md#21-especificação-dos-casos-de-uso) |
| Visual | Recorte de um diagrama existente, destacando as cardinalidades |
| Tempo | 1:15 |
| Apresentador | A definir |
| Estado | BASE DOCUMENTADA (revalidação independente das cardinalidades: L23) |

### Slide 9 — Requisitos, UML e banco

| Campo | Conteúdo |
|---|---|
| Mensagem principal | A rastreabilidade existe, mas ainda não é ponta a ponta |
| Conteúdo | 36 US com origem; 32 casos de uso especificados; CL-G com 16 classes e 18 relações, das quais 5 têm FK física conferida. Nenhuma cadeia completa requisito → classe → tabela está comprovada |
| Fonte | [Capítulo 22](projeto.md#22-matrizes-de-rastreabilidade) |
| Visual | Tabela de cobertura da seção 22.9 |
| Tempo | 1:00 |
| Apresentador | A definir |
| Estado | BASE DOCUMENTADA (vínculos diretos pendentes: L24) |

### Slide 10 — Processo Kanban e métricas

| Campo | Conteúdo |
|---|---|
| Mensagem principal | O processo é registrado no GitLab institucional |
| Conteúdo | Métricas obrigatórias da FS I: Cycle Time, Lead Time, Throughput e WIP (Diretrizes §2). **Nenhum valor** é apresentado sem dados reais |
| Fonte | [Capítulos 10 e 23](projeto.md#10-metodologia-kanban); Diretrizes §2 e §6 (R67) |
| Visual | Board e gráficos a partir dos dados reais, quando fornecidos |
| Tempo | 1:00 |
| Apresentador | A definir |
| Estado | 🚧 EM CONSTRUÇÃO — L25 (evidências das issues e risco de conformidade da contribuição individual) e L26 (métricas) |

### Slide 11 — Dificuldades, decisões e aprendizados

| Campo | Conteúdo |
|---|---|
| Mensagem principal | Item obrigatório: dificuldades e aprendizagem com o processo |
| Conteúdo | Dificuldades e decisões já registradas, por exemplo a correção de cardinalidades no Workbench (AUD-M2-003), as divergências entre fontes (seções 15.6 e 22.6) e as decisões V1. As **aprendizagens** são relato da equipe e ainda não foram fornecidas |
| Fonte | [Capítulos 16, 17 e 22](projeto.md#165-limitações-e-pendências); relato da equipe |
| Visual | Lista curta |
| Tempo | 1:00 |
| Apresentador | A definir |
| Estado | 🚧 EM CONSTRUÇÃO — L29 (relato de dificuldades e aprendizagens da equipe, alinhado à avaliação 360° coletiva, L30) |

### Slide 12 — Conclusão

| Campo | Conteúdo |
|---|---|
| Mensagem principal | Modelagem documentada e validada estruturalmente; pendências explícitas |
| Conteúdo | Síntese: base documental estruturada e modelo de dados com integridade estrutural verificada. Sem afirmar implementação, homologação ou avaliação da cliente |
| Fonte | [Capítulo 9.6](projeto.md#96-conclusão-condicional); [capítulo 24](projeto.md#24-limitações-e-pendências) |
| Visual | Três tópicos-síntese |
| Tempo | 0:30 |
| Apresentador | A definir |
| Estado | BASE DOCUMENTADA (avaliação da cliente não localizada: L08) |

## Pendências para fechar a apresentação

- **L29:** produzir os slides definitivos a partir deste roteiro e definir os apresentadores.
- **L32:** exportar os visuais que estão só no Figma, se forem usados.
- **L25, L26:** fornecer as evidências e métricas do GitLab (slide 10).
- **L29, L30:** relato de dificuldades e aprendizagens (slide 11).
- **L02:** confirmar o calendário definitivo.
