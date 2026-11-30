> **HISTÓRICO (preservado na Rodada 4P.4, 30/11/2026).** Versão de 23 slides e 14:10, anterior à sincronização com a V1.1, as máquinas de estados e o protótipo candidato. A versão vigente é [ROTEIRO_HENRIQUE_M3_FINAL.md](ROTEIRO_HENRIQUE_M3_FINAL.md).

# Roteiro de Henrique Bonatto — Apresentação Final da M3

> **Classificação:** RASCUNHO · NÃO HOMOLOGADO. Roteiro preliminar exclusivo para o apresentador único, sincronizado com as notas ocultas da página `13:2` do Figma `Zd6KzeEU816Hubpjvr9nX3`. A fala representa o trabalho coletivo da equipe.
> **Duração planejada:** 14:10 (meta de cerca de 105 palavras por minuto, incluindo cliques da demonstração). **Não confirmada por ensaio.** Margem até o limite acadêmico (15:00): 0:50.

| Bloco | Slides | Tempo |
|---|---|---|
| Abertura e pitch | 01–03 | 1:35 |
| Equipe e produto | 04–05 | 0:55 |
| Experiência | 06–07 | 1:40 |
| Engenharia de software | 08–11 | 2:00 |
| Banco de dados | 12–18 | 5:10 |
| Processo do semestre | 19–21 | 1:35 |
| Encerramento | 22–23 | 1:15 |
| **Total** | **23** | **14:10** |

**Antes de começar:** Figma aberto no modo apresentação na página `Apresentação Final — M3 · Encerramento Consolidado`; protótipo testado no mesmo navegador; reserva R15 pronta como plano B.

## 01 · Rede de Apoio a Cuidadores de Idosos (0:15 · acumulado 0:15)

FALA: "Boa noite, professor. Sou o Henrique e falo em nome da equipe do Rede de Apoio. Hoje encerramos o semestre mostrando o projeto inteiro." APONTAR: a frase central e a tela de login à direita. RESSALVA: é um protótipo; o aplicativo não está implementado. TRANSIÇÃO: "Tudo começa com uma situação comum." FONTE: protótipo T01 (Figma 6223:6272).

## 02 · O problema (0:40 · acumulado 0:55)

FALA: "Imagine a Dona Helena, cuidada por uma rede familiar fictícia: a Ana é a Familiar Principal; o Bruno e a Carla ajudam. O Bruno tem plantão às duas da tarde e surge um imprevisto. A troca é combinada por mensagem, e se perde o que importa: quem assume, quando foi combinado e o que já foi feito. A RFP fala desse risco: dose duplicada, esquecimento e ansiedade." APONTAR: QUEM → QUANDO → O QUE; depois a frase de baixo. RESSALVA: personagens e situação fictícios. TRANSIÇÃO: "Para responder a essas três perguntas, montamos o PM Canvas." FONTE: RFP (R69 §1); M2 e M3 v1.

## 03 · Uma rede única para o cuidado compartilhado (0:40 · acumulado 1:35)

FALA: "A nossa proposta é uma rede única para o cuidado compartilhado. São quatro pilares: rotina, com plantões e tarefas, que responde QUANDO; registros de diário e saúde, que respondem O QUE; a rede de cuidadores e família, que responde QUEM; e o histórico, que preserva o que foi feito. O objetivo SMART do PM Canvas era especificar essa solução até 8 de dezembro, ou seja, especificar, não implementar." APONTAR: os quatro cartões da esquerda para a direita; depois a faixa verde. TRANSIÇÃO: "Quem construiu isso?" FONTE: PM Canvas da M1 (Figma 5496:464 e 6007:1227).

## 04 · Quem constrói o Rede de Apoio (0:30 · acumulado 2:05)

FALA: "Somos quatro: Kauã, Ruan, David e eu, Henrique. Organizamos o trabalho em quatro frentes, que vêm desde a Milestone 1. Eu apresento hoje, mas o projeto é de todos." APONTAR: os cartões da esquerda para a direita; depois a faixa inferior. PENDÊNCIA: a equipe confirma a forma dos nomes e se quer dizer que todos participaram de requisitos, protótipo, UML e banco. TRANSIÇÃO: "Para quem é o produto?" FONTE: M1 S07; M2; M3 v1.

## 05 · Quem usa o Rede de Apoio (0:25 · acumulado 2:30)

FALA: "A Ana é a Familiar Principal, uma por rede. O Bruno e a Carla são de apoio, e os papéis se acumulam. O Profissional da Saúde é uma categoria própria. A Dona Helena só consulta o próprio cuidado. E ser plantonista não é papel: é uma condição da escala." APONTAR: cartões 01 a 04; depois a faixa azul. TRANSIÇÃO: "Como essas pessoas usam o produto?" FONTE: docs/02_BUSINESS_RULES/USERS_AND_ROLES.md; RF30/US-036.

## 06 · Site Map: 17 telas, uma jornada (0:25 · acumulado 2:55)

FALA: "Este é o Site Map, apresentado na Milestone 1: dezessete telas a partir da Home. Na demonstração vamos passar por duas áreas: a Agenda, com o calendário de plantões, e a Saúde, com os medicamentos." APONTAR: a caixa de entrada; depois AGENDA/T04 e SAÚDE/T08; depois a faixa verde. TRANSIÇÃO: "Vamos ver isso funcionando." FONTE: Site Map oficial (Figma 5003:42); M2 slide 06.

## 07 · Pedir, responder, assumir, registrar (1:15 · acumulado 4:10)

FALA: "Os passos estão neste slide; agora no protótipo." NAVEGAÇÃO: clicar em ABRIR PROTÓTIPO (abre na T04 semanal, Figma 6223:6364) e seguir: Solicitar troca → Enviar solicitação → Ver solicitações → Responder → Aceitar → Voltar ao calendário → Saúde → Registrar administração → Confirmar registro → Ver histórico → Corrigir registro → Salvar correção. FALA DURANTE OS CLIQUES: "Nos dados de exemplo do protótipo os nomes são outros: a Juliana pede a troca e o Bruno Lima aceita; é a mesma situação da rede da Dona Helena. A solicitação fica pendente e o responsável não muda até a resposta. Agora, na visão de quem recebe: aceitar. Só no aceite o responsável muda e sai o aviso N01. Na saúde, a administração registra o horário real e a autoria. E, se houver erro, a correção cria uma versão 2 vinculada, e a versão 1 continua lá." RESSALVAS: protótipo sem back-end, sem persistência e sem notificação real. Rotas conferidas só estruturalmente (leitura do Figma em 29/11/2026); o teste ao vivo é responsabilidade do ensaio. Não clicar fora do roteiro. PLANO B (só com os cinco passos deste slide, no mesmo tempo): "Se o protótipo não abrir, sigo pelas telas aqui. Passo 1, o calendário: nos dados de exemplo, a Juliana é a plantonista das dez às duas. Passo 2: ela pede a troca para o Bruno Lima, informa o motivo, e a solicitação fica pendente; o responsável ainda não muda. Passo 3: na visão de quem recebe, o Bruno vê o pedido com a versão do plantão e pode aceitar ou recusar; se o plantão tivesse mudado, o resultado seria um conflito. Passo 4: ele aceita, e só então o calendário mostra o Bruno como responsável e o aviso N01 é gerado. Passo 5: na saúde, uma administração registrada às 12h05 foi corrigida; o histórico mostra a versão 1 preservada e a versão 2 vinculada, com justificativa e autoria." Não usar as miniaturas da R15 para detalhes que não se leem no projetor. TRANSIÇÃO: "Por trás de cada clique há uma especificação." FONTE: página Fluxo Final — CORREÇÕES AUDITORIA (6223:6270), seção 6495:9547.

## 08 · Do problema ao requisito (0:30 · acumulado 4:40)

FALA: "A troca que acabamos de ver começa num requisito: o RF09. Ele gera duas histórias de usuário, solicitar e responder, que viram os casos de uso U-16 e U-17, usam a classe SolicitacaoTrocaPlantao e são guardadas na tabela solicitacao_troca_plantao. Embaixo, a natureza de cada ligação: o que é canônico, o que é documentado e o que é analítico." APONTAR: os cinco elos da esquerda para a direita; depois as etiquetas. RESSALVA: nenhuma cadeia está homologada; a ligação direta RF → tabela vem de uma análise não mesclada (PR #126). TRANSIÇÃO: "Cada elo tem um diagrama; primeiro, a jornada." FONTE: MATRIZ_RASTREABILIDADE_TECNICA.md.

## 09 · Da jornada aos casos de uso (0:30 · acumulado 5:10)

FALA: "O diagrama de atividades, à esquerda, mostra o fluxo geral do cuidado: planejar, autorizar, registrar e corrigir sem sobrescrever. Ele está aqui como panorama. À direita, o recorte do caso de uso UC-02 mostra quem faz o quê na troca: quem pede é um ator, quem responde é outro." APONTAR: o panorama do AT-G; depois as duas elipses e os dois atores do UC-02. RESSALVA: o AT-G é uma prancha geral consolidada depois da M2 (candidata, não homologada). TRANSIÇÃO: "E quais conceitos sustentam a troca?" FONTE: AT-G (6431:3326); UC-02 (M2, 6330:3376).

## 10 · Os conceitos por trás da troca (0:30 · acumulado 5:40)

FALA: "No modelo de classes, o Plantão e a Solicitação de Troca são coisas diferentes. O Membro da Rede se liga à troca três vezes: como solicitante, como destinatário e, quando houver resposta, como respondente, que por isso é zero ou um. Classe não é tabela: o banco vai implementar isso com outras decisões." APONTAR: MembroRede → Plantao (1 : 0..*) → SolicitacaoTrocaPlantao; depois a faixa das três associações. TRANSIÇÃO: "E como os objetos conversam na resposta?" FONTE: recorte didático nativo do CL-02 (M2, 6330:3396; artefato 6263:3484), sem acréscimos; completo na R14.

## 11 · Aceitar, recusar ou conflito de versão (0:30 · acumulado 6:10)

FALA: "Na sequência da resposta, o serviço revalida a versão do plantão. Há três caminhos: aceitar, que troca o responsável e dispara o N01; recusar, que não muda nada; e conflito 409, quando o plantão mudou enquanto a pessoa decidia. Guardem isso: é regra do serviço, não do banco." APONTAR: as três faixas alt, de cima para baixo; depois a caixa N01. TRANSIÇÃO: "Agora, onde essas informações ficam guardadas." FONTE: recorte didático nativo do SQ-02 (M2, 6353:3456; artefato 6265:3484), sem acréscimos; completo na R14.

## 12 · Modelo relacional completo (0:45 · acumulado 6:55)

FALA: "O banco completo já foi apresentado na Milestone 2: são 34 tabelas e 305 colunas no MySQL, com 79 chaves estrangeiras, 50 CHECKs e 44 UNIQUEs além das chaves primárias. Nesta milestone revisamos e documentamos esse modelo, e agora mostramos as regras que a própria estrutura impõe, recorte por recorte. Os seis diagramas nativos do Workbench estão na reserva." APONTAR: o panorama; depois os indicadores. RESSALVA: contagens do SQL consolidado e do dicionário físico; evidências de outubro de 2026. TRANSIÇÃO: "Começando por quem faz parte da rede." FONTE: 01_schema_completo_v1.sql; DICIONARIO_DE_DADOS_V1.md.

## 13 · A · Identidade e rede (0:55 · acumulado 7:50)

FALA: "A Dona Helena é uma pessoa_idosa. A rede_cuidado aponta para ela, e a UNIQUE uq_rede_idoso_v1 garante no máximo uma rede por pessoa nesta versão; como o perfil pode existir antes da rede, a relação é um para zero ou um. Ana, Bruno e Carla são membro_rede, e uma rede tem vários membros. Os papéis ficam em atribuicao_papel_familiar: a chave estrangeira composta com a categoria exige que o membro seja FAMILIAR, e a UNIQUE uq_papel_principal_rede impede duas Principais ativas." APONTAR: pessoa_idosa → rede_cuidado (1 : 0..1) → membro_rede (1 : 0..*) → atribuição; depois o quadro SQL × aplicação. RESSALVAS: o banco garante no máximo uma Principal; pelo menos uma Principal e um Profissional é responsabilidade da transação da aplicação (DB-002, DB-004). Omitidas do desenho: as FKs compostas para usuario, (usuario_titular_id, tipo_titular_exigido) e (usuario_id, tipo_usuario_exigido). TRANSIÇÃO: "Com a rede formada, vem a escala do Bruno." FONTE: SQL V1 (fk_rede_pessoa, uq_rede_idoso_v1, fk_membro_rede, fk_papel_membro_familiar, uq_papel_principal_rede).

## 14 · B · Plantões e trocas (0:55 · acumulado 8:45)

FALA: "O Bruno é responsável por um plantão: a chave composta rede_id e membro_responsavel_id aponta para membro_rede, garantida pela UNIQUE uq_membro_escopo. A solicitação de troca guarda os mesmos três papéis que vimos no diagrama de classes, com o respondente opcional. Como todas essas chaves repetem o rede_id, uma troca da rede da Dona Helena não consegue apontar para um plantão ou um membro de outra rede. Mas quem pode aceitar, o conflito 409 e o aviso N01 continuam no serviço." APONTAR: membro_rede → plantao → solicitação; depois os dois quadros. RESSALVA: nem toda FK é composta (fk_plantao_criador, omitida). TRANSIÇÃO: "Enquanto isso, a rotina de remédios continua." FONTE: SQL V1 (fk_plantao_membro, uq_membro_escopo, fk_troca_*).

## 15 · C1 · Medicação e programação (0:50 · acumulado 9:35)

FALA: "O medicamento tem regimes versionados, e cada regime tem horários. O previsto vira ocorrencia_programada, e o CHECK ck_ocorrencia_origem exige exatamente uma origem: tarefa ou horário. O que foi de fato dado fica em administracao_medicamento, como os 12h05 da demonstração. A UNIQUE uq_administracao_ocorrencia_v1 impede que a mesma ocorrência tenha duas administrações registradas. E uma ocorrência sem administração não prova omissão; só mostra que nada foi registrado." APONTAR: medicamento → regime → horário → ocorrência (CHECK) → administração (UNIQUE) → quadro. RESSALVAS: uq_administracao_ocorrencia_v1 = (rede_id, ocorrencia_id); a UNIQUE impede duplicidade da linha, não efeitos duplicados fora do banco; a administração avulsa existe quando autorizada; a autorização é do serviço (DB-011, DB-021, DB-029). TRANSIÇÃO: "E quando alguém erra um registro?" FONTE: SQL V1.

## 16 · C2 · Diário, consultas e anexos (0:45 · acumulado 10:20)

FALA: "Quando a Carla registra um cuidado e alguém erra, o original não é editado: cria-se uma correcao_registro_cuidado com número de versão, justificativa e autor, e a UNIQUE impede duas correções com a mesma versão. Esse é o padrão das correções tipadas. A correção que vimos no protótipo era de uma administração de medicamento, então usaria a tabela irmã correcao_administracao_medicamento, com o mesmo padrão; aqui mostramos a do registro de cuidado como exemplo. O anexo pertence a exatamente um pai, por causa do CHECK ck_anexo_pai." APONTAR: registro → correção; depois os três conectores do anexo; por fim a nota de rodapé sobre a correção de administração. RESSALVA: o modelo permite preservar o original, mas o SQL não bloqueia UPDATE nem DELETE; isso caberia à aplicação e à operação do banco (DB-008, DB-034, DB-035). TRANSIÇÃO: "E quem fez cada coisa?" FONTE: SQL V1.

## 17 · D · Governança e rastreabilidade (0:35 · acumulado 10:55)

FALA: "Três tabelas atravessam todos os domínios. A auditoria guarda quem fez, onde e com que resultado, inclusive acessos negados. A entrega técnica impede registrar duas vezes o mesmo aviso para a mesma pessoa. E a idempotência, com a chave do cliente, permite reconhecer um comando repetido, como um clique duplo. Não existe central de notificações: os avisos aparecem nas telas." APONTAR: as três colunas; depois a faixa inferior. RESSALVA: a UNIQUE sustenta a detecção da repetição, mas devolver o mesmo resultado e registrar a negação são tarefas do serviço. TRANSIÇÃO: "O que o banco prova, e o que não prova." FONTE: SQL V1.

## 18 · Integridade estrutural × comportamento (0:25 · acumulado 11:20)

FALA: "O SQL foi importado num MySQL 8.4 real, e oito testes negativos mostraram que o banco rejeita duplicidade, chave inválida e CHECK violado. O modelo do Workbench bate com o SQL nas 79 chaves. Já autorização, transações, imutabilidade e idempotência dependem de uma aplicação que ainda não existe." APONTAR: os quatro indicadores da esquerda; depois os quatro itens da direita. RESSALVA: evidências de 13 e 16/10/2026, não reexecutadas; não afirmar conformidade formal com formas normais. TRANSIÇÃO: "Tudo isso foi construído em três milestones." FONTE: testes_estruturais.json; RELATORIO_FINAL.md; RELATORIO_WORKBENCH_NATIVO.md.

## 19 · Três milestones, um produto (0:40 · acumulado 12:00)

FALA: "Na Milestone 1, concebemos o produto: PM Canvas, requisitos, Site Map e o protótipo. Na Milestone 2, especificamos: protótipo corrigido, dezenove artefatos de modelagem, entre diagramas UML, recortes do banco e EER, e o banco de 34 tabelas. Na Milestone 3, consolidamos: pranchas integradas, o documento final em 25 capítulos, o dicionário físico e a rastreabilidade. Ao todo foram 190 issues no Kanban do GitLab." APONTAR: os três cartões e os totais. RESSALVA: o banco e os diagramas da M2 foram revisados na M3, não criados nela. TRANSIÇÃO: "E como medimos esse processo?" FONTE: GitLab projeto6 (coleta de 29/11/2026); INVENTARIO_NARRATIVO_M1_M2_M3.md.

## 20 · As quatro métricas do Kanban (0:30 · acumulado 12:30)

FALA: "Pela regra oficial, só conta o fechamento da issue, que acontece depois da validação. Nenhuma issue está fechada hoje e não há fechamento definitivo, então o Throughput oficial é zero e os tempos oficiais ainda não existem. Pelo quadro, que é o aceite da equipe, o semestre tem mediana de 5,2 dias de Lead Time e 1,7 hora de Cycle Time, com 186 de 190 concluídas." APONTAR: o cartão OFICIAL; depois os quatro cartões auxiliares; depois o WIP. RESSALVAS: houve um fechamento nativo (#34), revertido em 9 segundos; pela convenção operacional da equipe, que não é regra do professor, fechamento revertido não conta. O Cycle Time auxiliar usa 138 issues elegíveis entre as 186 com label Closed; a população total é 190. Conclusão no quadro não é fechamento. TRANSIÇÃO: "Vejamos o ritmo." FONTE: METRICAS_CONSOLIDADAS_SEMESTRE (R67 §2 e §6; oficina R70).

## 21 · Ritmo de entregas e trabalho em andamento (0:25 · acumulado 12:55)

FALA: "As entregas vieram em ondas, uma antes de cada milestone. O WIP chegou no máximo a 5, abaixo do teto de seis sugerido pela oficina; passou de quatro só em duas semanas da M3, e a média foi 0,9." APONTAR: as três faixas do gráfico de conclusões; depois o pico de WIP em S46–S47. RESSALVAS: semanas em UTC−4; S48 parcial; zero = semana sem conclusão. O slide da M2 mostrava 77/19 porque usou semanas em UTC. TRANSIÇÃO: "O que foi difícil." FONTE: METRICAS_CONSOLIDADAS_SEMESTRE.json.

## 22 · Dificuldades e aprendizados (0:45 · acumulado 13:40)

FALA: "As maiores dificuldades foram transformar regras de negócio em restrições do banco, isolar cada rede com chaves compostas, corrigir cardinalidades entre UML, EER e SQL, aceitar que classe não é tabela e separar o que o banco garante do que fica com a aplicação." [ESPAÇO RESERVADO: aprendizados reais relatados pela equipe; não preencher em nome dos integrantes.] APONTAR: a coluna de dificuldades; depois a de aprendizados. TRANSIÇÃO: "Voltando à Dona Helena." FONTE: projeto.md, capítulos 16, 19 e 22.

## 23 · O que entregamos (0:30 · acumulado 14:10)

FALA: "O Bruno pediu, a Carla assumiu, e nada se perdeu: no modelo e no protótipo, quem, quando e o quê ficam registrados. Entregamos requisitos, protótipo, diagramas UML, o banco de dados e o processo documentado, ou seja, a especificação completa para as próximas fases. O aplicativo ainda não está implementado. Obrigado." APONTAR: a frase e a ressalva; depois os cinco cartões. TRANSIÇÃO: perguntas (reserva R01–R15). FONTE: RFP §5 (codificação fora do escopo da FS I). Fim: 14:10 planejados; duração ainda não confirmada por ensaio.

## Pendências antes do ensaio

- Aprendizados reais da equipe (slide 22).
- Confirmação da forma dos nomes e da frase de participação (slide 04).
- Teste ao vivo do link e das rotas do protótipo (slide 07); se falhar, usar o PLANO B oral do slide 07 (cinco passos).
- Atualização das métricas se houver fechamentos após a Monitoria 3 (slides 20–21).
