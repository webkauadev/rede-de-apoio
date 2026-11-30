"""Catálogo da central de diagramas do portal.

Cada entrada descreve UM artefato atual. Versões históricas e originais protegidos
aparecem em `historico` e não contam como artefatos independentes.

Campos:
- id, titulo, dominio (A, B, C, D, Geral), categoria, tipo
- versao, estado (estado de validação), estrategia (A reutilização vetorial,
  B reconstrução programática, C visualização nativa preservada)
- arquivo: caminho relativo a entrega/m3-final-2026 (ativo embutido no portal)
- objetivo, explicacao, requisitos, regras
- fonte (texto), figma (file_key, node) quando houver, editavel
- spec: título de seção do projeto.md ("19.1") ou caminho de documento
- historico: lista de (rótulo, caminho relativo ou URL)

Os textos de objetivo e explicação resumem títulos, subtítulos e rodapés dos próprios
frames e as especificações citadas; requisitos vêm dos rodapés dos frames.
"""

WORK = "ljFSoPfNcvDgZtdR2sHmti"
CANON = "tcyj2fkTXei2CJbqaRxqCp"
GH_EVID = "https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/"

CATEGORIAS = [
    ("geral", "Arquitetura geral"),
    ("sitemap", "Site Map"),
    ("uc", "Casos de uso"),
    ("at", "Atividades"),
    ("cl", "Classes"),
    ("sq", "Sequências"),
    ("mt", "Máquinas de estados"),
    ("db", "Modelos relacionais"),
    ("eer", "EER"),
]

DOMINIOS = {
    "A": "A · Pessoas, identidade e rede",
    "B": "B · Organização dos cuidados",
    "C": "C · Registros, saúde e rastreabilidade",
    "D": "D · Governança e suporte técnico",
    "Geral": "Geral (A–D)",
}

CAND = "Candidato 4P.4 · não homologado"
CAND_VIS = "Candidato 4P.4 (correção visual, sem mudança semântica) · não homologado"
M2 = "Original M2 · aprovado na auditoria individual 4P.4"

D = []


def add(**k):
    k.setdefault("historico", [])
    k.setdefault("regras", "—")
    k.setdefault("interativo", None)
    D.append(k)


# ------------------------------------------------------------------ arquitetura geral
add(id="AT-G", titulo="Jornada principal do cuidado colaborativo", dominio="Geral", categoria="at", tipo="Diagrama de atividades UML",
    versao="Entrega final M2 (v1)", estado=M2, estrategia="A", arquivo="img/uml/AT-G_6431-3326.png",
    objetivo="Mostrar o fluxo principal e as alternativas críticas da V1 em três partições.",
    explicacao="Atividades, decisões e fluxos entre o Familiar Principal, o responsável autorizado e os serviços. Validação antes de expor dados ou registrar (RNF01/RNF03); bootstrap restrito (DB-002); original imutável (RNF02); N02/N04 não comprovam omissão clínica.",
    requisitos="RNF01, RNF02, RNF03; jornada geral (seção 17.2)", regras="DB-002; RNF02",
    fonte="Figma canônico, frame 6431:3326", figma=(CANON, "6431:3326"), editavel="Figma (frame protegido)", spec="17.2")
add(id="UC-G", titulo="Objetivos essenciais dos usuários", dominio="Geral", categoria="geral", tipo="Casos de uso UML (visão sistêmica)",
    versao="Entrega final M2 (v1)", estado=M2, estrategia="A", arquivo="img/uml/UC-G_6432-3326.png",
    objetivo="Recorte executivo com quatro perfis de participação e dezesseis objetivos documentados.",
    explicacao="Visão sistêmica sem fluxos de tela; os casos detalhados estão em UC-01, UC-02 e UC-03.",
    requisitos="Cobertura RF/US declarada na seção 20.4", fonte="Figma canônico, frame 6432:3326", figma=(CANON, "6432:3326"),
    editavel="Figma (frame protegido)", spec="20.4")
add(id="SQ-G", titulo="Da programação ao registro do cuidado", dominio="Geral", categoria="geral", tipo="Sequência UML integrada",
    versao="Entrega final M2 (v1)", estado=M2, estrategia="A", arquivo="img/uml/SQ-G_6433-3326.png",
    objetivo="Cenário principal: consultar o dia e registrar uma administração efetivamente realizada.",
    explicacao="Autorização, persistência e auditoria no caminho principal. Replay idempotente e 409 ficam fora deste cenário (tratados em SQ-IDEM e SQ-02).",
    requisitos="RF07, RF16, RNF01, RNF02", fonte="Figma canônico, frame 6433:3326", figma=(CANON, "6433:3326"),
    editavel="Figma (frame protegido)", spec="18.4")
add(id="CL-G", titulo="Núcleo conceitual integrado", dominio="Geral", categoria="geral", tipo="Classes UML",
    versao="Candidata 4P.4 (V1.1)", estado=CAND, estrategia="A + B", arquivo="img/uml/m3-4p4/CL-G-C_8121-3326.svg",
    objetivo="Integrar as 16 classes essenciais e as 18 associações canônicas de CL-01, CL-02 e CL-03.",
    explicacao="Recorte seletivo: associações de domínio não são FKs SQL. No candidato, SolicitacaoTrocaPlantao ganha cancelar() (RC-01), invalidar() (RC-02, DC-01) e metadados de encerramento (MIG-01). A vista interativa foi reconstruída a partir dos dados do frame candidato e permite selecionar classes e consultar associações e multiplicidades.",
    requisitos="Agrupados por CL-01, CL-02 e CL-03 (seção 22.7)", regras="RC-01, RC-02, DC-01, MIG-01",
    fonte="Figma de trabalho, frame 8121:3326", figma=(WORK, "8121:3326"), editavel="Figma (arquivo de trabalho)", spec="19.4",
    interativo="clg",
    historico=[("CL-G original (entrega M2)", "img/uml/CL-G_6434-3326.png"),
               ("PDF vetorial ampliável", "img/uml/m3-4p4/CL-G-C_8121-3326.pdf")])
add(id="DB-G", titulo="Persistência do núcleo de cuidado", dominio="Geral", categoria="geral", tipo="Modelo físico seletivo",
    versao="Candidata 4P.4 (V1.1)", estado=CAND, estrategia="A", arquivo="img/uml/m3-4p4/DB-G-C_8122-3326.svg",
    objetivo="Projetar 17 das 34 tabelas do SQL V1.1 candidato com FKs destacadas.",
    explicacao="Visão seletiva; para as 81 relações, consultar o EER-G completo ou o banco interativo deste portal.",
    requisitos="Seção 22.8", regras="MIG-01", fonte="Figma de trabalho, frame 8122:3326", figma=(WORK, "8122:3326"),
    editavel="Figma (arquivo de trabalho)", spec="16.3",
    historico=[("DB-G original (V1)", "img/uml/DB-G_6435-3326.png"), ("PDF vetorial ampliável", "img/uml/m3-4p4/DB-G-C_8122-3326.pdf")])
add(id="EER-G", titulo="Acesso ao modelo Workbench V1.1", dominio="Geral", categoria="geral", tipo="Prancha de acesso ao EER",
    versao="Candidata 4P.4 (V1.1)", estado=CAND, estrategia="A", arquivo="img/uml/m3-4p4/EER-G-C_8122-3453.svg",
    objetivo="Referenciar o EER V1.1 candidato (MIG-01), derivado do V1 histórico sem alterar o layout.",
    explicacao="V1 histórica: 34 tabelas e 79 FKs, preservada. V1.1: 81 FKs. As vistas nativas estão na categoria EER.",
    requisitos="—", regras="MIG-01", fonte="Figma de trabalho, frame 8122:3453", figma=(WORK, "8122:3453"),
    editavel="Figma (arquivo de trabalho); `.mwb` V1.1", spec="16.6",
    historico=[("EER-G original (V1)", "img/uml/EER-G_6438-3326.png")])

# ------------------------------------------------------------------ site map
add(id="SITEMAP", titulo="Site Map — 17 telas", dominio="Geral", categoria="sitemap", tipo="Mapa de navegação",
    versao="Figma canônico (5003:42)", estado="Snapshot versionado; protótipo candidato pendente de teste humano", estrategia="C",
    arquivo="img/sitemap/SiteMap_5003-42.png",
    objetivo="Mostrar as 17 telas e a hierarquia de navegação por perfil.",
    explicacao="Exportação do frame do Site Map. Os estados candidatos são deltas das telas base (seção 15).",
    requisitos="Telas T01–T17 (seção 14.4)", fonte="Figma canônico, frame 5003:42", figma=(CANON, "5003:42"),
    editavel="Figma", spec="14.2")

# ------------------------------------------------------------------ casos de uso
add(id="UC-01", titulo="Pessoas, identidade e rede", dominio="A", categoria="uc", tipo="Casos de uso UML",
    versao="Original M2", estado=M2, estrategia="A", arquivo="img/uml/m2/UC-01_6250-3484.png",
    objetivo="Casos de uso de pessoas, identidade e rede de cuidado.",
    explicacao="Sem defeito na auditoria individual; não há versão candidata. Associações contínuas, sem seta.",
    requisitos="RF01–05, RF22, RF24, RF30 · US-001–007, US-026, US-028, US-036", fonte="Figma canônico, frame 6250:3484",
    figma=(CANON, "6250:3484"), editavel="Figma (frame protegido)", spec="20.1",
    historico=[("Captura histórica de 16/10/2026", GH_EVID + "6250-3484.png?raw=true")])
add(id="UC-02", titulo="Organização dos cuidados", dominio="B", categoria="uc", tipo="Casos de uso UML",
    versao="Candidata 4P.4", estado=CAND, estrategia="A", arquivo="img/uml/m3-4p4/UC-02-C_8118-3326.svg",
    objetivo="Casos de uso de plantões, trocas e tarefas, com o cancelamento pelo solicitante.",
    explicacao="Novo caso “Cancelar a própria solicitação pendente”: só o solicitante autorizado cancela (RC-01). NT-02 (invalidação automática) é regra do sistema, não caso de uso.",
    requisitos="RF06–10, RF20–21 · US-008–014, US-023–025", regras="RC-01, RC-02, DC-01; fluxos A-C1, X-C2, X-C3",
    fonte="Figma de trabalho, frame 8118:3326", figma=(WORK, "8118:3326"), editavel="Figma (arquivo de trabalho)", spec="20.2",
    historico=[("UC-02 original (M2)", "img/uml/m2/UC-02_6262-3484.png"), ("Captura histórica de 16/10/2026", GH_EVID + "6262-3484.png?raw=true")])
add(id="UC-03", titulo="Registros e acompanhamento", dominio="C", categoria="uc", tipo="Casos de uso UML",
    versao="Candidata 4P.4 (correção visual)", estado=CAND_VIS, estrategia="A", arquivo="img/uml/m3-4p4/UC-03-C_8136-3326.svg",
    objetivo="Diário, medicamentos, saúde, histórico e governança: ações autorizadas e eventos automáticos.",
    explicacao="Correção visual: a associação C15 deixou de atravessar a elipse “Consultar histórico de cuidados”. NT-01–NT-04 são notas, não casos de uso.",
    requisitos="RF11–19, RF23, RF25–29 · US-015–022, US-027, US-029–036", fonte="Figma de trabalho, frame 8136:3326",
    figma=(WORK, "8136:3326"), editavel="Figma (arquivo de trabalho)", spec="20.3",
    historico=[("UC-03 original (M2)", "img/uml/m2/UC-03_6270-3484.png"), ("Captura histórica de 16/10/2026", GH_EVID + "6270-3484.png?raw=true")])

# ------------------------------------------------------------------ classes
add(id="CL-01", titulo="Pessoas, identidade e rede", dominio="A", categoria="cl", tipo="Classes UML",
    versao="Candidata 4P.4 (correção visual)", estado=CAND_VIS, estrategia="A", arquivo="img/uml/m3-4p4/CL-01-C_8126-3326.svg",
    objetivo="Classes de pessoas, identidade e rede; associações conceituais, não tabelas.",
    explicacao="Correção visual de sete sobreposições e dois textos cortados do original; classes, atributos, operações e multiplicidades preservados.",
    requisitos="RF01–05, RF22, RF24, RF30", fonte="Figma de trabalho, frame 8126:3326", figma=(WORK, "8126:3326"),
    editavel="Figma (arquivo de trabalho)", spec="19.1",
    historico=[("CL-01 original (M2)", "img/uml/m2/CL-01_6255-3484.png"), ("Captura histórica de 16/10/2026", GH_EVID + "6255-3484.png?raw=true")])
add(id="CL-02", titulo="Organização dos cuidados", dominio="B", categoria="cl", tipo="Classes UML",
    versao="Candidata 4P.4 (V1.1)", estado=CAND, estrategia="A", arquivo="img/uml/m3-4p4/CL-02-C_8117-3327.svg",
    objetivo="Plantões, trocas, tarefas e compromissos, com cancelamento, invalidação e autoria do encerramento.",
    explicacao="Três papéis de MembroRede na troca (solicitante, destinatário, respondente 0..1); metadados de encerramento [0..1] (MIG-01); operações cancelar() e invalidar(motivo).",
    requisitos="RF06–10, RF20–21 · US-008–014, US-023–025", regras="RC-01, RC-02, DC-01, MIG-01",
    fonte="Figma de trabalho, frame 8117:3327", figma=(WORK, "8117:3327"), editavel="Figma (arquivo de trabalho)", spec="19.2",
    historico=[("CL-02 original (M2)", "img/uml/m2/CL-02_6263-3484.png"), ("Captura histórica de 16/10/2026", GH_EVID + "6263-3484.png?raw=true")])
add(id="CL-03", titulo="Saúde e rastreabilidade", dominio="C", categoria="cl", tipo="Classes UML",
    versao="Candidata 4P.4 (correção visual)", estado=CAND_VIS, estrategia="A", arquivo="img/uml/m3-4p4/CL-03-C_8127-3326.svg",
    objetivo="Registros imutáveis, medicamentos, consultas e anexos — modelo de domínio, não o banco.",
    explicacao="R06 e R10 omitidas conforme contrato (omissão didática). Correção visual: multiplicidades de R07, R08 e R09 fora dos conectores.",
    requisitos="RF11–19, RF23, RF25–29, RNF01–03", fonte="Figma de trabalho, frame 8127:3326", figma=(WORK, "8127:3326"),
    editavel="Figma (arquivo de trabalho)", spec="19.3",
    historico=[("CL-03 original (M2)", "img/uml/m2/CL-03_6272-3484.png"), ("Captura histórica de 16/10/2026", GH_EVID + "6272-3484.png?raw=true")])

# ------------------------------------------------------------------ sequências
add(id="SQ-01", titulo="Autenticação e autorização contextual", dominio="A", categoria="sq", tipo="Sequência UML",
    versao="Candidata 4P.4 (correção visual)", estado=CAND_VIS, estrategia="A", arquivo="img/uml/m3-4p4/SQ-01-C_8134-3326.svg",
    objetivo="Autenticar não concede, por si só, acesso ao cuidado.",
    explicacao="Fragmento alt aninhado: credenciais válidas → contexto autorizado ou negado (registro de evento NEGADO na auditoria); credenciais inválidas → falha genérica.",
    requisitos="RF02, RF30, RNF01 · US-002, US-035, US-036", fonte="Figma de trabalho, frame 8134:3326", figma=(WORK, "8134:3326"),
    editavel="Figma (arquivo de trabalho)", spec="18.1",
    historico=[("SQ-01 original (M2)", "img/uml/m2/SQ-01_6257-3484.png"), ("Captura histórica de 16/10/2026", GH_EVID + "6257-3484.png?raw=true")])
add(id="SQ-02", titulo="Solicitação e resposta de troca", dominio="B", categoria="sq", tipo="Sequência UML",
    versao="Candidata 4P.4", estado=CAND, estrategia="A", arquivo="img/uml/m3-4p4/SQ-02-C_8119-3326.svg",
    objetivo="Solicitar e responder uma troca de plantão com atualização condicional.",
    explicacao="Guardas de aceite e recusa exigem PENDENTE. 409 só para quem está autorizado e encontra a solicitação não pendente ou a versão obsoleta (devolve o estado atual). 403 para quem não tem vínculo vigente: negado e auditado, sem expor a solicitação. A autorização é verificada antes da leitura.",
    requisitos="RF09–10 · US-012–014", regras="RC-01, RC-02, DC-01; DB-006; contrato de concorrência",
    fonte="Figma de trabalho, frame 8119:3326", figma=(WORK, "8119:3326"), editavel="Figma (arquivo de trabalho)", spec="18.2",
    historico=[("SQ-02 original (M2)", "img/uml/m2/SQ-02_6265-3484.png"), ("Captura histórica de 16/10/2026", GH_EVID + "6265-3484.png?raw=true")])
add(id="SQ-03", titulo="Registrar administração de medicamento", dominio="C", categoria="sq", tipo="Sequência UML",
    versao="Candidata 4P.4 (correção visual)", estado=CAND_VIS, estrategia="A", arquivo="img/uml/m3-4p4/SQ-03-C_8135-3326.svg",
    objetivo="Administração é fato realizado e imutável: validação antes do registro.",
    explicacao="N03 somente no caminho autorizado; sem permissão ou contexto válido, acessoNegado(). Correção posterior gera nova versão vinculada.",
    requisitos="RF16, RF25, RNF01–02 · US-019, US-029", fonte="Figma de trabalho, frame 8135:3326", figma=(WORK, "8135:3326"),
    editavel="Figma (arquivo de trabalho)", spec="18.3",
    historico=[("SQ-03 original (M2)", "img/uml/m2/SQ-03_6273-3484.png"), ("Captura histórica de 16/10/2026", GH_EVID + "6273-3484.png?raw=true")])
add(id="SQ-IDEM", titulo="Conclusão idempotente de tarefa", dominio="B", categoria="sq", tipo="Sequência UML",
    versao="Rodada 4P.2 (revisada no complemento 4P.4)", estado="Candidato (regras autorizadas individualmente) · não homologado",
    estrategia="A", arquivo="img/uml/m3-4p/SQ-IDEM_8096-3326.svg",
    objetivo="Mostrar a ordem harmonizada dos comandos idempotentes (US-025).",
    explicacao="Autorização vigente → identificação da chave e do payload → só então estado e versão. A/B sem escrita; C1 (tarefa CONCLUIDA ou CANCELADA) e C2 (versão obsoleta) com ROLLBACK; C3 COMMIT; N03 após o COMMIT.",
    requisitos="RF21 · US-025", regras="RC-06, D-06; DB-021, DB-032, DB-038",
    fonte="Figma de trabalho, frame 8096:3326", figma=(WORK, "8096:3326"), editavel="Figma (arquivo de trabalho)", spec="18.5")

# ------------------------------------------------------------------ máquinas de estados
add(id="MT-01", titulo="Solicitação de troca de plantão", dominio="B", categoria="mt", tipo="Máquina de estados UML",
    versao="Rodada 4P.1", estado="Candidato (D-02, D-08, DC-01) · não homologado", estrategia="A", arquivo="img/uml/m3-4p/MT-01_8093-3326.svg",
    objetivo="Ciclo de vida de SolicitacaoTrocaPlantao.status.",
    explicacao="PENDENTE → ACEITA, RECUSADA ou CANCELADA (cancelada pelo solicitante ou invalidada por alteração, cancelamento ou encerramento do plantão). Operações rejeitadas (409) não são transições.",
    requisitos="US-012, US-013", regras="RC-01, RC-02, RC-07; DB-006", fonte="Figma de trabalho, frame 8093:3326",
    figma=(WORK, "8093:3326"), editavel="Figma (arquivo de trabalho)", spec="17.3")
add(id="MT-02", titulo="Tarefa", dominio="B", categoria="mt", tipo="Máquina de estados UML",
    versao="Rodada 4P.1", estado="Candidato · não homologado", estrategia="A", arquivo="img/uml/m3-4p/MT-02_8094-3326.svg",
    objetivo="Ciclo de vida de Tarefa.status.",
    explicacao="Ciclo único da V1; conclusão única sem reabertura (DB-007, DB-032); cancelamento restrito ao desligamento de membro (DB-028, D-05).",
    requisitos="US-024, US-025", regras="DB-007, DB-028, DB-032; D-05", fonte="Figma de trabalho, frame 8094:3326",
    figma=(WORK, "8094:3326"), editavel="Figma (arquivo de trabalho)", spec="17.3")
add(id="MT-03", titulo="Plantão", dominio="B", categoria="mt", tipo="Máquina de estados UML",
    versao="Rodada 4P.1", estado="Candidato (D-03, DC-01) · não homologado", estrategia="A", arquivo="img/uml/m3-4p/MT-03_8095-3326.svg",
    objetivo="Ciclo de vida persistido de Plantao.situacao × condição temporal exibida.",
    explicacao="Encerramento derivado (fim_em ≤ agora e AGENDADO), sem transição persistida; CONCLUIDO é valor reservado. Versão e histórico append-only (DB-022).",
    requisitos="US-008, US-011, US-013", regras="RC-03; D-03, DC-01; DB-022", fonte="Figma de trabalho, frame 8095:3326",
    figma=(WORK, "8095:3326"), editavel="Figma (arquivo de trabalho)", spec="17.3")
add(id="MT-04", titulo="Anexo (estado técnico)", dominio="C", categoria="mt", tipo="Máquina de estados UML",
    versao="Rodada 4P.1", estado="Candidato · não homologado", estrategia="A", arquivo="img/uml/m3-4p/MT-04_8095-3364.svg",
    objetivo="Máquina mínima de Anexo.estadoTecnico.",
    explicacao="Validação de conteúdo e rejeição de inválidos (DB-037); um original por anexo (DB-013); sem estado de interface.",
    requisitos="US-027", regras="DB-013, DB-037", fonte="Figma de trabalho, frame 8095:3364",
    figma=(WORK, "8095:3364"), editavel="Figma (arquivo de trabalho)", spec="17.3")

# ------------------------------------------------------------------ modelos relacionais
add(id="DB-A", titulo="Identidade e rede", dominio="A", categoria="db", tipo="Recorte físico (SQL V1)",
    versao="Candidata 4P.4 (correção visual)", estado=CAND_VIS, estrategia="A", arquivo="img/uml/m3-4p4/DB-A-C_8129-3326.svg",
    objetivo="Chaves, vínculos e cardinalidades físicas de identidade e rede.",
    explicacao="Recorte com campos selecionados; FKs de autoria e restrições adicionais ficam no SQL consolidado.",
    requisitos="RF01–05", fonte="Figma de trabalho, frame 8129:3326", figma=(WORK, "8129:3326"),
    editavel="Figma; `rede_de_apoio_v1.mwb`", spec="16.4", historico=[("DB-A original (M2)", "img/uml/m2/DB-A_6259-3484.png")])
add(id="DB-B", titulo="Organização dos cuidados (V1.1)", dominio="B", categoria="db", tipo="Recorte físico (SQL V1.1)",
    versao="Candidata 4P.4 (V1.1)", estado=CAND, estrategia="A", arquivo="img/uml/m3-4p4/DB-B-C_8120-3326.svg",
    objetivo="Tabelas de plantões, trocas, tarefas e conclusões com as 5 colunas e 2 FKs da MIG-01.",
    explicacao="A FK física de conclusao_tarefa permite 0..*; a cardinalidade efetiva por ciclo é 0..1 (uq_conclusao_ciclo). As FKs de encerramento da MIG-01 são anuláveis (0..1 — 0..*).",
    requisitos="RF06–10, RF21", regras="MIG-01; RC-01, RC-02", fonte="Figma de trabalho, frame 8120:3326", figma=(WORK, "8120:3326"),
    editavel="Figma; `rede_de_apoio_v1_1_candidata.mwb`", spec="16.6", historico=[("DB-B original (V1)", "img/uml/m2/DB-B_6266-3484.png")])
add(id="DB-C1", titulo="Medicação e programação", dominio="C", categoria="db", tipo="Recorte físico (SQL V1)",
    versao="Candidata 4P.4 (correção visual)", estado=CAND_VIS, estrategia="A", arquivo="img/uml/m3-4p4/DB-C1-C_8129-3414.svg",
    objetivo="Medicamento, regime, horário, ocorrência programada e administração.",
    explicacao="Uma ocorrência tem origem em tarefa OU horário de regime; administração avulsa é permitida na V1.",
    requisitos="RF14–17", fonte="Figma de trabalho, frame 8129:3414", figma=(WORK, "8129:3414"),
    editavel="Figma; `rede_de_apoio_v1.mwb`", spec="16.4", historico=[("DB-C1 original (M2)", "img/uml/m2/DB-C1_6275-3484.png")])
add(id="DB-C2", titulo="Diário, consultas e anexos", dominio="C", categoria="db", tipo="Recorte físico (SQL V1)",
    versao="Candidata 4P.4 (correção visual)", estado=CAND_VIS, estrategia="A", arquivo="img/uml/m3-4p4/DB-C2-C_8129-3479.svg",
    objetivo="Originais imutáveis, correções tipadas e anexo com um único pai.",
    explicacao="CHECKs, XOR e demais restrições têm como fonte o SQL V1; o EER é vista temática.",
    requisitos="RF11–12, RF18–19, RF23, RNF02", fonte="Figma de trabalho, frame 8129:3479", figma=(WORK, "8129:3479"),
    editavel="Figma; `rede_de_apoio_v1.mwb`", spec="16.4", historico=[("DB-C2 original (M2)", "img/uml/m2/DB-C2_6276-3484.png")])
add(id="DB-D", titulo="Governança e rastreabilidade", dominio="D", categoria="db", tipo="Recorte físico (SQL V1)",
    versao="Original M2", estado=M2, estrategia="A", arquivo="img/uml/m2/DB-D_6287-3485.png",
    objetivo="Auditoria, preferências N03/N04, notificações N01–N04 e idempotência.",
    explicacao="Recorte físico editável; sem defeito na auditoria individual.",
    requisitos="RF25–29, RNF01", fonte="Figma canônico, frame 6287:3485", figma=(CANON, "6287:3485"),
    editavel="Figma (frame protegido); `rede_de_apoio_v1.mwb`", spec="16.4")
add(id="DB-V11", titulo="Modelo físico V1.1 completo — explorador interativo", dominio="Geral", categoria="db",
    tipo="Reconstrução programática (dados do MySQL)", versao="V1.1 candidata (MIG-01)",
    estado="Derivado de estrutura_fisica_v1_1.json (extração do MySQL 8.0.46/8.4.11); candidato · não homologado",
    estrategia="B", arquivo=None,
    objetivo="Consultar as 34 tabelas, 310 colunas, 81 FKs, 56 CHECKs e 156 índices e navegar pelas relações.",
    explicacao="Selecione uma tabela: o diagrama mostra a tabela, as tabelas que ela referencia (à esquerda) e as que a referenciam (à direita), com cardinalidade física calculada a partir da nulidade e da unicidade das colunas da FK.",
    requisitos="Seção 22.8", regras="MIG-01; RN-001–RN-011 (garantia estrutural parcial)",
    fonte="entrega/sql-eer/v1-1-candidata-mig01/estrutura_fisica_v1_1.json", figma=None,
    editavel="`01_schema_completo_v1_1_candidata.sql`; `rede_de_apoio_v1_1_candidata.mwb`", spec="16.6", interativo="banco")

# ------------------------------------------------------------------ EER nativos V1.1
for vid, nome, dom, cx in [("geral", "Geral", "Geral", "34 tabelas · 81 conexões"),
                           ("identidade_rede", "Identidade e rede", "A", "10 tabelas · 14 conexões"),
                           ("agenda_tarefas", "Agenda e tarefas", "B", "11 tabelas · 32 conexões (+2 da MIG-01)"),
                           ("medicacao", "Medicação", "C", "10 tabelas · 22 conexões"),
                           ("diario_consultas", "Diário e consultas", "C", "11 tabelas · 25 conexões"),
                           ("suporte_tecnico", "Suporte técnico", "D", "10 tabelas · 20 conexões")]:
    add(id="EER-" + vid.split("_")[0].upper()[:4] if vid != "geral" else "EER-GERAL", titulo=f"Workbench V1.1 — {nome}", dominio=dom, categoria="eer",
        tipo="EER nativo (MySQL Workbench CE 8.0.47)", versao="V1.1 candidata (MIG-01)",
        estado="Exportação nativa; SQL↔MWB com 0 diferenças; candidato · não homologado", estrategia="C",
        arquivo=f"img/banco/v1-1-candidata/diagrama_{vid}.svg",
        objetivo=f"Vista nativa do modelo físico V1.1: {cx}.",
        explicacao="Layout da V1 preservado; só solicitacao_troca_plantao cresce. Os CHECKs não são representados pelo Workbench e são verificados no SQL.",
        requisitos="—", regras="MIG-01", fonte="`rede_de_apoio_v1_1_candidata.mwb`", figma=None,
        editavel="`rede_de_apoio_v1_1_candidata.mwb`", spec="16.6",
        historico=[(f"V1 histórica — {nome} (PNG)", f"img/banco/diagrama_{vid}.png")])

# Ajuste dos IDs das vistas EER (legíveis e únicos)
_EER_IDS = {"img/banco/v1-1-candidata/diagrama_geral.svg": "EER-V11-G", "img/banco/v1-1-candidata/diagrama_identidade_rede.svg": "EER-V11-A",
            "img/banco/v1-1-candidata/diagrama_agenda_tarefas.svg": "EER-V11-B", "img/banco/v1-1-candidata/diagrama_medicacao.svg": "EER-V11-C1",
            "img/banco/v1-1-candidata/diagrama_diario_consultas.svg": "EER-V11-C2", "img/banco/v1-1-candidata/diagrama_suporte_tecnico.svg": "EER-V11-D"}
for e in D:
    if e["arquivo"] in _EER_IDS:
        e["id"] = _EER_IDS[e["arquivo"]]

CATALOGO = D
