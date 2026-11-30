# Sincronização integral dos entregáveis — Rodada 4P.4

> **Natureza:** inventário de propagação das alterações introduzidas nas Rodadas 4P, 4P.1, 4P.2 e 4P.3 (D-01–D-19, DC-01–DC-03, RC-01–RC-07, CC-01–CC-03, MIG-01, MT-01–MT-04, SQ-IDEM, protótipo candidato). As regras foram autorizadas individualmente pelo usuário e integradas na branch do PR #140; **não** há aprovação coletiva, homologação docente nem validação da cliente.
> **Data:** 30/11/2026. **Escopo funcional:** inalterado.

## 1. Hierarquia de fontes

1. **Baseline histórica preservada:** 30 RF, 3 RNF, 36 US, 125 critérios aprovados; SQL e `.mwb` V1 (34 tabelas, 79 FKs, 50 CHECKs); `Fluxo Final` canônico; pranchas e artefatos da M2 no Figma protegido.
2. **Decisões autorizadas:** [DECISOES_E_REGRAS_CANDIDATAS_M3.md](DECISOES_E_REGRAS_CANDIDATAS_M3.md) (D-01–D-19, DC-01–DC-03).
3. **Fontes integradas na branch candidata:** regras, matriz O-01–O-29, critérios complementares CC-01–CC-03, UC-02, contrato de concorrência e catálogo de estados (seções "Rodada 4P.2" em `docs/`).
4. **Artefatos da V1.1:** SQL, `.mwb`, extração física, seis vistas EER (34 tabelas, 310 colunas, 81 FKs, 56 CHECKs, 156 índices), diagramas candidatos e protótipo candidato.
5. **Aprovações humanas pendentes:** aprovação coletiva (merge do PR #140), teste humano do protótipo (L17), ensaio (L29/L04), cliente (L07, L08/L31, L11), professor (L02, L03).

## 2. Classificação dos artefatos

Legenda: **A** atualizado nesta rodada · **S** necessitava sincronização e foi sincronizado · **H** histórico preservado · **O** omissão didática justificada · **D** dependente de informação humana.

| Artefato | Classe | Situação e evidência |
|---|---|---|
| Requisitos (`REQUIREMENTS_INDEX.yaml`, capítulo 12) | H | Baseline de 30 RF e 3 RNF inalterada; nenhuma regra candidata cria requisito |
| User Stories (`USER_STORIES_INDEX.yaml`) | H | 36 US inalteradas; 31 com caso de uso e 5 com nota sistêmica |
| Critérios de aceite (`ACCEPTANCE_CRITERIA.yaml`) | A (4P.2) | 125 aprovados preservados; CC-01–CC-03 no bloco separado `complementary_criteria` |
| Regras de negócio (`BUSINESS_RULES.md`) | A (4P.2) | RC-01–RC-07 e DC-01 integradas como candidatas |
| Permissões (`PERMISSIONS_MATRIX.md`) | A (4P.2) | Matriz O-01–O-29 integrada como candidata |
| Casos de uso (UC-02.md; capítulo 21) | A | Fluxos A-C1, X-C2, X-C3 (4P.2); UC-02 candidato visual (4P.4) |
| Diagramas de classes (CL-02, CL-G) | S | Versões candidatas `8117:3327`, `8121:3326`; CL-01 e CL-03 com correção visual candidata `8126:3326`, `8127:3326` (auditoria individual) |
| Diagramas de sequência (SQ-02, SQ-G, SQ-IDEM) | S / O | SQ-02 candidato `8119:3326`; SQ-G sem a troca (O); SQ-IDEM (4P) |
| Máquinas de estados (MT-01–MT-04) | A (4P–4P.2) | Página `8092:3326`; incorporadas à apresentação (slide 12, R16–R20) |
| Diagramas de atividades (AT-G) | O | Jornada geral não muda com as regras candidatas |
| Casos de uso gerais (UC-G) | O | Recorte executivo de 16 objetivos já inclui "Solicitar troca" |
| Site Map (`SITEMAP.md`) | H | 17 telas inalteradas; estados candidatos são deltas das telas base |
| Protótipo candidato | S | Nove pontos de partida (duplicado removido); 49 exportações em `img/prototipo/candidato-4p4/` |
| Estados e jornadas (`SCREEN_STATES.md`, `SCREENS_CATALOG.md`) | S | Seções candidatas da 4P.4 com as exportações |
| `SCREEN_REGISTRY.yaml`, `STATE_MATRIX.yaml`, `FIGMA_REGISTRY.yaml` | S | Blocos `candidate_*_4p4` separados; blocos canônicos e validador intactos |
| SQL e Workbench | A (4P.2–4P.3) | V1.1 candidata sincronizada; sem defeito novo comprovado, portanto não modificados nesta rodada |
| Dicionário (`DICIONARIO_DE_DADOS_V1.md`) | A (4P.3) | Anexo V1.1 com relações, cardinalidades e precondição |
| Diagramas relacionais (DB-B, DB-G, EER-G) | S | Versões candidatas `8120:3326`, `8122:3326`, `8122:3453`; DB-A, DB-C1, DB-C2 com correção visual candidata `8129:3326`, `8129:3414`, `8129:3479`; DB-D sem mudança (H) |
| Matriz de rastreabilidade técnica; capítulo 22 | S | Seções 9.4 e 10; `projeto.md` 22.12 |
| Documentação acadêmica (`projeto.md`) | S | Capítulos 15 (15.7.3), 16 (versões), 18–20 (candidatos), 22 (22.12), 24 (L17, L29) |
| Apresentação (Figma `Zd6KzeEU816Hubpjvr9nX3`) | S | 24 slides; reserva R01–R31; versão anterior em `36:2` e `36:940` |
| Roteiro de Henrique | S | `acervo/05-roteiros/ROTEIRO_HENRIQUE_M3_FINAL.md` (14:20); versão anterior preservada |
| HTML privado de ensaio | S | Regenerado fora do repositório; cópia anterior preservada; não publicado |
| Acervo (índice, catálogos, manifesto) | S | Grupo 8 de diagramas, catálogo de apresentações, catálogo do protótipo |
| Contexto dos agentes (README, AGENTS, CLAUDE, CURRENT_PROJECT_STATE, PROJECT_DECISIONS, AI_DESIGN_CONTRACT) | S | Seção de hierarquia de fontes da Rodada 4P.4 |
| Métricas (capítulo 23, coleta de 29/11) | H | Preservadas; nenhuma métrica nova |
| Aprendizados, avaliações e regularização acadêmica | D | Dependem da equipe, da cliente e do professor |

## 3. Inconsistências encontradas e corrigidas

| Inconsistência | Correção |
|---|---|
| CL-02 só com `aceitar()` e `recusar()` | CL-02 e CL-G candidatos com `cancelar()`, `invalidar(motivo)` e metadados de encerramento |
| UC-02 sem cancelamento; SQ-02 sem rejeição de solicitação não pendente | UC-02 e SQ-02 candidatos |
| DB-B, DB-G e EER-G com a V1 (79 FKs) como atual | Versões candidatas V1.1 (81 FKs), V1 identificada como histórico |
| Pontos de partida da Pessoa Idosa como "Flow 1" e "Flow 2" (duplicado), diferentes do documentado | Início nomeado; duplicado removido; nove pontos de partida |
| Matriz tela × atributo com divergências já corrigidas descritas como atuais | Diagnóstico preservado e situação atual na seção 9.4 |
| Apresentação com protótipo anterior, contagens da V1 e sem as máquinas de estados | Slides 07–13, 15, 19, 20 e 24 atualizados; slide 12 novo; reserva R15–R31 |
| Notas e roteiro com nomes e cliques do protótipo anterior (Bruno Lima, `6223:6364`) | Falas, navegação e plano B reescritos para o protótipo candidato |
| HTML de ensaio com rolagem horizontal em celular (até 168 px) | CSS corrigido; 0 px de transbordo em 375 px nos 24 slides |
| Textos que descreviam regras autorizadas como "não integradas" | Harmonizados na 4P.3; conferidos nesta rodada |
| Menções a 79 FKs e 50 CHECKs sem identificação de versão em textos atuais | Qualificadas como V1 histórica onde descrevem o estado atual |

## 4. Complemento — auditoria individual dos diagramas

A aprovação parcial da 4P.4 pediu a auditoria técnica e visual de **todos** os diagramas. O inventário com os 14 campos por diagrama, as evidências e as correções está em [**AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md**](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md).

- **Achados corrigidos:** os 7 achados da auditoria parcial (CL-02-C, UC-02-C, SQ-02-C, DB-B-C, CL-G/DB-G, slide 15, R29).
- **Defeitos nos originais protegidos:** CL-01, CL-03, SQ-01, SQ-03, UC-03, DB-A, DB-C1, DB-C2 e CL-G. Foram corrigidos em versões candidatas de correção visual; os originais ficaram preservados.
- **SQ-IDEM:** a guarda C1 se sobrepunha a uma mensagem; corrigido.
- **Propagação:** slides 9, 11, 12 e 15; reserva R20, R27–R30; roteiro, notas e HTML privado.

## 5. Rodada 5 — documentação acadêmica interativa

- **Portal:** [`portal/dist/rede-de-apoio-portal.html`](portal/dist/rede-de-apoio-portal.html), autocontido e offline, gerado por `portal/build_portal.py` a partir de `projeto.md`, dos registros YAML, da matriz técnica, da extração física V1.1 e das métricas consolidadas. Arquitetura, estratégia por diagrama, testes e limitações em [`portal/README.md`](portal/README.md).
- **`projeto.md` — diagramas candidatos como imagem principal:** nos capítulos 18–20, as versões candidatas corrigidas de SQ-01, SQ-02, SQ-03, CL-01, CL-02, CL-03, UC-02 e UC-03 passaram a ser a imagem principal. UC-01, sem candidato, passou a usar a exportação atual do frame. As capturas de 16/10/2026 e as exportações dos originais continuam como evidência histórica, por link.
- **`projeto.md` — vistas do Workbench:** na seção 16.2, as seis vistas exibidas são as da V1.1 candidata; as da V1 histórica continuam por link.
- **Inalterados:** SQL, Workbench, aplicação, Figma protegido, apresentação e HTML privado de ensaio.
