# Roteiro de Henrique Bonatto — Apresentação Final da M3

> **Classificação:** RASCUNHO · NÃO HOMOLOGADO. Roteiro exclusivo para o apresentador único, sincronizado com as notas ocultas da página `13:2` do Figma `Zd6KzeEU816Hubpjvr9nX3` (versão da Rodada 4P.4, 30/11/2026). A fala representa o trabalho coletivo da equipe.
> **Duração planejada:** 14:20 (860 s; cerca de 80–118 palavras por minuto, incluindo os cliques da demonstração). **Não confirmada por ensaio.** Margem até o limite acadêmico (15:00): 0:40.
> **O que mudou na 4P.4:** demonstração no protótipo candidato (página `8098:3326` do Figma de trabalho); slides 08–11 com as regras candidatas de cancelamento e invalidação; slide novo 12 com as máquinas de estados e a SQ-IDEM; slides 13, 15 e 19 com a V1.1 candidata (MIG-01), apresentada como evolução da V1 e não como banco novo; reserva R16–R31. Versão anterior preservada em [ROTEIRO_HENRIQUE_M3_FINAL_v1_2026-11-29.md](ROTEIRO_HENRIQUE_M3_FINAL_v1_2026-11-29.md) e na página histórica `36:2` do Figma.

| Bloco | Slides | Tempo |
|---|---|---|
| Abertura e pitch | 01–03 | 1:35 |
| Equipe e produto | 04–05 | 0:55 |
| Experiência | 06–07 | 1:40 |
| Engenharia de software | 08–12 | 2:35 |
| Banco de dados | 13–19 | 4:50 |
| Processo do semestre | 20–22 | 1:30 |
| Encerramento | 23–24 | 1:15 |
| **Total** | **24** | **14:20** |

**Antes de começar:** Figma aberto no modo apresentação na página `Apresentação Final — M3 · Encerramento Consolidado`; protótipo candidato testado no mesmo navegador (pontos de partida "4P · Troca — solicitante" e "4P · Troca — destinatária"); reserva R15 pronta como plano B.

## 01 · Rede de Apoio a Cuidadores de Idosos (0:15 · acumulado 0:15)

FALA: "Boa noite, professor. Sou o Henrique e falo em nome da equipe do Rede de Apoio. Hoje encerramos o semestre mostrando o projeto inteiro." APONTAR: a frase central e a tela de login à direita. RESSALVA: é um protótipo; o aplicativo não está implementado. TRANSIÇÃO: "Tudo começa com uma situação comum." FONTE: protótipo candidato T01 (Figma de trabalho 8103:18210; original 6223:6272).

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

FALA: "Os passos estão neste slide; agora no protótipo candidato." NAVEGAÇÃO: clicar em ABRIR PROTÓTIPO (abre no ponto de partida "4P · Troca — solicitante", T04 semanal, Figma de trabalho 8098:3328) e seguir: Gerenciar → Solicitar troca → Enviar solicitação (fica pendente). Trocar de fluxo no menu do protótipo para "4P · Troca — destinatária" (8098:3909) e seguir: Responder → Aceitar (aviso N01) → Saúde → Medicamento A → Registrar administração → Confirmar → Ver histórico → Corrigir → Salvar correção. FALA DURANTE OS CLIQUES: "Nos dados de exemplo do protótipo os nomes são outros: a Juliana pede a troca e a Marina Souza responde; é a mesma situação da rede da Dona Helena. A solicitação fica pendente e o responsável não muda até a resposta; quem pediu ainda pode cancelar. Agora, na visão de quem recebe: aceitar. Só no aceite o responsável muda e sai o aviso N01. Se o plantão tivesse mudado antes, a resposta seria rejeitada com 409. Na saúde, a administração registra o horário real e a autoria. E, se houver erro, a correção cria uma versão 2 vinculada, e a versão 1 continua lá." RESSALVAS: protótipo candidato (versão B corrigida, Figma de trabalho), sem back-end, sem persistência e sem notificação real; não é a versão oficial antes do teste humano e da aprovação coletiva. Rotas conferidas só estruturalmente (984/984 arestas, Rodada 4P.1); o teste ao vivo é responsabilidade do ensaio. Não clicar fora do roteiro. PLANO B (só com os cinco passos deste slide, no mesmo tempo): "Se o protótipo não abrir, sigo pelas telas aqui. Passo 1, o calendário: a Juliana é a plantonista das dez às duas. Passo 2: ela pede a troca para a Marina, com justificativa opcional, e a solicitação fica pendente; o responsável ainda não muda, e ela ainda pode cancelar. Passo 3: na visão de quem recebe, a Marina vê o pedido com a versão do plantão e pode aceitar ou recusar; se o plantão tivesse mudado, a resposta seria rejeitada com 409. Passo 4: ela aceita, e só então o calendário mostra a Marina como responsável e o aviso N01 aparece. Passo 5: na saúde, uma administração foi corrigida; o histórico mostra a versão 1 preservada e a versão 2 vinculada, com justificativa e autoria." A R15 tem as 14 capturas em tamanho maior; não usar as miniaturas para detalhes que não se leem no projetor. TRANSIÇÃO: "Por trás de cada clique há uma especificação." FONTE: Figma de trabalho ljFSoPfNcvDgZtdR2sHmti, página 8098:3326 (pontos de partida 8098:3328 e 8098:3909); capturas em img/prototipo/candidato-4p4/.

## 08 · Do problema ao requisito (0:30 · acumulado 4:40)

FALA: "A troca que acabamos de ver começa num requisito: o RF09. Ele gera duas histórias de usuário, solicitar e responder, que viram os casos de uso U-16 e U-17, usam a classe SolicitacaoTrocaPlantao e são guardadas na tabela solicitacao_troca_plantao. O cancelamento e a invalidação entraram nesta milestone como regras candidatas, ainda sem aprovação coletiva." APONTAR: os cinco elos da esquerda para a direita; depois as etiquetas e a nota de baixo. RESSALVA: nenhuma cadeia está homologada; a ligação direta RF → tabela vem de uma análise não mesclada (PR #126); RC-01, RC-02 e CC-01 a CC-03 estão integradas só na branch candidata. TRANSIÇÃO: "Cada elo tem um diagrama; primeiro, a jornada." FONTE: MATRIZ_RASTREABILIDADE_TECNICA.md (seções 3 e 10).

## 09 · Da jornada aos casos de uso (0:30 · acumulado 5:10)

FALA: "O diagrama de atividades, à esquerda, mostra o fluxo geral do cuidado: planejar, autorizar, registrar e corrigir sem sobrescrever. À direita, o recorte do UC-02 mostra quem faz o quê na troca: quem pede, quem responde e, em destaque, um caso novo: só quem pediu pode cancelar. A invalidação não é caso de uso; é uma regra do sistema." APONTAR: o panorama do AT-G; depois as três elipses e os atores do UC-02. RESSALVA: o AT-G é uma prancha geral candidata, não homologada, e não detalha a troca (omissão didática registrada); o UC-02 candidato está no Figma de trabalho (8118:3326) e o original da M2 foi preservado. TRANSIÇÃO: "E quais conceitos sustentam a troca?" FONTE: AT-G (6431:3326); UC-02 candidato (8118:3326); completo na R28.

## 10 · Os conceitos por trás da troca (0:30 · acumulado 5:40)

FALA: "No modelo de classes, o Plantão e a Solicitação de Troca são coisas diferentes. O Membro da Rede se liga à troca como solicitante, destinatário e, quando houver resposta, respondente. Em destaque, o que a M3 acrescentou: o encerramento e as operações cancelar e invalidar. Classe não é tabela: o banco implementa isso com outras decisões." APONTAR: MembroRede → Plantao (1 : 0..*) → SolicitacaoTrocaPlantao; depois as linhas em âmbar; depois a faixa das três associações. TRANSIÇÃO: "E como os objetos conversam na resposta?" FONTE: recorte didático do CL-02 candidato (Figma de trabalho 8117:3327); completo na R27.

## 11 · Aceitar, recusar ou rejeitar (409 · 403) (0:30 · acumulado 6:10)

FALA: "Na sequência da resposta, o serviço revalida a versão do plantão e o estado da solicitação. As guardas exigem a solicitação PENDENTE. Aceitar troca o responsável e dispara o N01; recusar não muda nada; o 409 devolve o estado atual quando a solicitação já não está pendente ou o plantão mudou; e o 403 nega e audita quem não tem vínculo vigente, sem revelar a solicitação. 409 e 403 são resultados da operação, não estados." APONTAR: as quatro faixas alt, de cima para baixo; depois a caixa N01. RESSALVA: a atualização condicional (WHERE status = PENDENTE) foi testada só no SQL; a aplicação não existe. TRANSIÇÃO: "E esses estados, como se encadeiam?" FONTE: recorte didático do SQ-02 candidato (8119:3326); completo na R29.

## 12 · Estados e idempotência: o que a M3 acrescentou (0:35 · acumulado 6:45)

FALA: "Na M2, estados e repetição de comandos ficaram em nota. Na M3, detalhamos esse comportamento em quatro máquinas de estados e uma sequência. A da troca mostra os três finais possíveis e os quatro motivos de cancelamento. As outras cobrem tarefa, plantão e anexo, e a SQ-IDEM mostra como uma conclusão repetida devolve o mesmo resultado, sem duplicar." APONTAR: a MT-01 à esquerda; depois as quatro miniaturas. RESSALVAS: regras candidatas (RC-01 a RC-07, DC-01 a DC-03), autorizadas individualmente, sem aprovação coletiva nem homologação; diagramas completos nas reservas R16 a R20; não ler detalhes nas miniaturas. TRANSIÇÃO: "Agora, onde essas informações ficam guardadas." FONTE: Figma de trabalho, página 8092:3326 (MT-01 8093:3326 a SQ-IDEM 8096:3326); REVISAO_TECNICA_UML_E_BANCO_M3.md, seções 14 a 16.

## 13 · Modelo relacional completo (0:45 · acumulado 7:30)

FALA: "O banco completo já foi apresentado na Milestone 2, com 34 tabelas, 305 colunas, 79 chaves estrangeiras e 50 CHECKs. Nesta milestone revisamos esse modelo e, para guardar o motivo e o autor de cada cancelamento de troca, criamos uma versão candidata, a V1.1: 310 colunas, 81 chaves estrangeiras e 56 CHECKs, com o mesmo layout no Workbench. A V1 continua preservada. Agora, as regras que a própria estrutura impõe, recorte por recorte." APONTAR: o panorama; depois os indicadores; por fim o cartão da V1 histórica. RESSALVA: a V1.1 é candidata, sem aprovação coletiva; o banco não é novidade da M3; contagens do SQL V1.1 e da extração física de 30/11/2026. TRANSIÇÃO: "Começando por quem faz parte da rede." FONTE: arquivos/sql/v1-1-candidata/; estrutura_fisica_v1_1.json; DICIONARIO_DE_DADOS_V1.md (anexo V1.1).

## 14 · A · Identidade e rede (0:45 · acumulado 8:15)

FALA: "A Dona Helena é uma pessoa_idosa. A rede_cuidado aponta para ela, e a UNIQUE uq_rede_idoso_v1 garante no máximo uma rede por pessoa; como o perfil pode existir antes da rede, a relação é um para zero ou um. Ana, Bruno e Carla são membro_rede. Os papéis ficam em atribuicao_papel_familiar: a chave composta com a categoria exige que o membro seja FAMILIAR, e a UNIQUE uq_papel_principal_rede impede duas Principais ativas." APONTAR: pessoa_idosa → rede_cuidado (1 : 0..1) → membro_rede (1 : 0..*) → atribuição; depois o quadro SQL × aplicação. RESSALVAS: o banco garante no máximo uma Principal; pelo menos uma Principal e um Profissional é responsabilidade da transação da aplicação (DB-002, DB-004). Omitidas do desenho: as FKs compostas para usuario, (usuario_titular_id, tipo_titular_exigido) e (usuario_id, tipo_usuario_exigido). TRANSIÇÃO: "Com a rede formada, vem a escala do Bruno." FONTE: SQL V1.1, tabelas inalteradas desde a V1 (fk_rede_pessoa, uq_rede_idoso_v1, fk_membro_rede, fk_papel_membro_familiar, uq_papel_principal_rede).

## 15 · B · Plantões e trocas (0:55 · acumulado 9:10)

FALA: "O Bruno é responsável por um plantão: a chave composta rede_id e membro_responsavel_id aponta para membro_rede, garantida pela UNIQUE uq_membro_escopo. A solicitação de troca guarda os três papéis do diagrama de classes, com o respondente opcional. Na V1.1, em destaque, ela também guarda motivo, origem e autor do encerramento, e seis CHECKs impedem combinações incoerentes. Como as chaves compostas repetem o rede_id, uma troca não aponta para plantão ou membro de outra rede. A nova chave para usuario é simples, porque usuario não pertence a uma rede. Mas quem pode aceitar ou cancelar, o 409 e o N01 continuam no serviço." APONTAR: membro_rede → plantao → solicitação; depois as três linhas em âmbar (duas FKs separadas: composta para membro_rede, simples para usuario); depois os dois quadros. RESSALVAS: nem toda FK é composta (fk_plantao_criador, omitida; fk_troca_encerrada_usuario, simples); a MIG-01 exige que não haja solicitações CANCELADAS anteriores (precondição PC1, testada). TRANSIÇÃO: "Enquanto isso, a rotina de remédios continua." FONTE: SQL V1.1 (fk_plantao_membro, uq_membro_escopo, fk_troca_*, ck_troca_enc_*).

## 16 · C1 · Medicação e programação (0:40 · acumulado 9:50)

FALA: "O medicamento tem regimes versionados, e cada regime tem horários. O previsto vira ocorrencia_programada, e o CHECK ck_ocorrencia_origem exige exatamente uma origem: tarefa ou horário. O que foi de fato dado fica em administracao_medicamento, como os 12h05 da demonstração, e a UNIQUE impede duas administrações para a mesma ocorrência. Ocorrência sem administração não prova omissão." APONTAR: medicamento → regime → horário → ocorrência (CHECK) → administração (UNIQUE) → quadro. RESSALVAS: uq_administracao_ocorrencia_v1 = (rede_id, ocorrencia_id); a UNIQUE impede duplicidade da linha, não efeitos duplicados fora do banco; a administração avulsa existe quando autorizada; a autorização é do serviço (DB-011, DB-021, DB-029). TRANSIÇÃO: "E quando alguém erra um registro?" FONTE: SQL V1.1, tabelas inalteradas desde a V1.

## 17 · C2 · Diário, consultas e anexos (0:40 · acumulado 10:30)

FALA: "Quando alguém erra um registro, o original não é editado: cria-se uma correcao_registro_cuidado com número de versão, justificativa e autor, e a UNIQUE impede duas correções com a mesma versão. A correção do protótipo era de uma administração, então usa a tabela irmã correcao_administracao_medicamento, com o mesmo padrão. E o anexo pertence a exatamente um pai, pelo CHECK ck_anexo_pai." APONTAR: registro → correção; depois os três conectores do anexo; por fim a nota de rodapé sobre a correção de administração. RESSALVA: o modelo permite preservar o original, mas o SQL não bloqueia UPDATE nem DELETE; isso caberia à aplicação e à operação do banco (DB-008, DB-034, DB-035). TRANSIÇÃO: "E quem fez cada coisa?" FONTE: SQL V1.1, tabelas inalteradas desde a V1.

## 18 · D · Governança e rastreabilidade (0:35 · acumulado 11:05)

FALA: "Três tabelas atravessam todos os domínios. A auditoria guarda quem fez, onde e com que resultado, inclusive acessos negados. A entrega técnica impede registrar duas vezes o mesmo aviso para a mesma pessoa. E a idempotência, com a chave do cliente, permite reconhecer um comando repetido, como um clique duplo. Não existe central de notificações: os avisos aparecem nas telas." APONTAR: as três colunas; depois a faixa inferior. RESSALVA: a UNIQUE sustenta a detecção da repetição, mas devolver o mesmo resultado e registrar a negação são tarefas do serviço. TRANSIÇÃO: "O que o banco prova, e o que não prova." FONTE: SQL V1.1, tabelas inalteradas desde a V1.

## 19 · Integridade estrutural × comportamento (0:30 · acumulado 11:35)

FALA: "A V1 foi importada num MySQL 8.4, com oito testes negativos aprovados. A V1.1 foi validada em MySQL 8.0.46 e 8.4.11: vinte testes de domínio e dois de concorrência, e o Workbench reaberto bate com o SQL nas 81 chaves, sem diferenças. Já autorização, transações e idempotência dependem de uma aplicação que ainda não existe." APONTAR: os quatro indicadores da esquerda; depois os quatro itens da direita. RESSALVA: os 56 CHECKs são verificados só no SQL, porque o Workbench não os representa; evidências da V1 de 13 e 16/10/2026, não reexecutadas; da V1.1, de 30/11/2026; validação estrutural, não homologação; não afirmar conformidade formal com formas normais. TRANSIÇÃO: "Tudo isso foi construído em três milestones." FONTE: testes_estruturais.json; RELATORIO_WORKBENCH_NATIVO.md; v1-1-candidata-mig01/README.md.

## 20 · Três milestones, um produto (0:40 · acumulado 12:15)

FALA: "Na Milestone 1, concebemos o produto: PM Canvas, requisitos, Site Map e o protótipo. Na Milestone 2, especificamos: protótipo corrigido, dezenove artefatos de modelagem, entre diagramas UML, recortes do banco e EER, e o banco de 34 tabelas. Na Milestone 3, consolidamos: pranchas integradas, o documento final em 25 capítulos, o dicionário físico, a rastreabilidade e o comportamento detalhado, com as máquinas de estados e a versão candidata do banco. Ao todo foram 190 issues no Kanban do GitLab." APONTAR: os três cartões e os totais. RESSALVA: o banco e os diagramas da M2 foram revisados na M3, não criados nela. TRANSIÇÃO: "E como medimos esse processo?" FONTE: GitLab projeto6 (coleta de 29/11/2026); INVENTARIO_NARRATIVO_M1_M2_M3.md.

## 21 · As quatro métricas do Kanban (0:30 · acumulado 12:45)

FALA: "Pela regra oficial, só conta o fechamento da issue, depois da validação. Como nenhuma está fechada, o Throughput oficial é zero e os tempos oficiais não existem. Pelo quadro, a mediana do semestre é 5,2 dias de Lead Time e 1,7 hora de Cycle Time, com 186 de 190 concluídas." APONTAR: o cartão OFICIAL; depois os quatro cartões auxiliares; depois o WIP. RESSALVAS: houve um fechamento nativo (#34), revertido em 9 segundos; pela convenção operacional da equipe, que não é regra do professor, fechamento revertido não conta. O Cycle Time auxiliar usa 138 issues elegíveis entre as 186 com label Closed; a população total é 190. Conclusão no quadro não é fechamento. TRANSIÇÃO: "Vejamos o ritmo." FONTE: METRICAS_CONSOLIDADAS_SEMESTRE (R67 §2 e §6; oficina R70).

## 22 · Ritmo de entregas e trabalho em andamento (0:20 · acumulado 13:05)

FALA: "As entregas vieram em ondas, uma antes de cada milestone. O WIP chegou no máximo a 5, abaixo do teto sugerido, e a média foi 0,9." APONTAR: as três faixas do gráfico de conclusões; depois o pico de WIP em S46–S47. RESSALVAS: semanas em UTC−4; S48 parcial; zero = semana sem conclusão. O slide da M2 mostrava 77/19 porque usou semanas em UTC. TRANSIÇÃO: "O que foi difícil." FONTE: METRICAS_CONSOLIDADAS_SEMESTRE.json.

## 23 · Dificuldades e aprendizados (0:45 · acumulado 13:50)

FALA: "As maiores dificuldades foram transformar regras de negócio em restrições do banco, isolar cada rede com chaves compostas, corrigir cardinalidades entre UML, EER e SQL, aceitar que classe não é tabela e separar o que o banco garante do que fica com a aplicação." [ESPAÇO RESERVADO: aprendizados reais relatados pela equipe; não preencher em nome dos integrantes.] APONTAR: a coluna de dificuldades; depois a de aprendizados. TRANSIÇÃO: "Voltando à Dona Helena." FONTE: projeto.md, capítulos 16, 19 e 22.

## 24 · O que entregamos (0:30 · acumulado 14:20)

FALA: "O Bruno pediu, a Carla assumiu, e nada se perdeu: no modelo e no protótipo, quem, quando e o quê ficam registrados. Entregamos requisitos, protótipo, diagramas UML, o banco de dados e o processo documentado; nesta milestone, também o comportamento detalhado e a versão candidata do banco. O aplicativo ainda não está implementado. Obrigado." APONTAR: a frase e a ressalva; depois os cinco cartões e a nota de baixo. TRANSIÇÃO: perguntas (reserva R01–R31). FONTE: RFP §5 (codificação fora do escopo da FS I). Fim: 14:20 planejados; duração ainda não confirmada por ensaio.

## Pendências antes do ensaio

- Aprendizados reais da equipe (slide 23); não preencher em nome dos integrantes.
- Confirmação da forma dos nomes e da frase de participação (slide 04).
- Teste ao vivo do link, da troca de fluxo e das rotas do protótipo candidato (slide 07); se falhar, usar o PLANO B oral (cinco passos) e a R15.
- Cronometragem real e teste em projetor (L29/L04); a duração de 14:20 é planejada.
- Atualização das métricas se houver fechamentos após a Monitoria 3 (slides 21–22).
- Aprovação coletiva das regras candidatas e da V1.1 (merge do PR #140); até lá, falar delas como candidatas.
