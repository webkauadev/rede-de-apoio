<!--
Classificação: RASCUNHO · NÃO HOMOLOGADO.
Origem: missão M3-APRESENTAÇÃO-04 (2026-11-29), arquivo de trabalho local
`m3_preparacao_defesa.md` (seção 1, roteiro de fala), copiado sem alteração do texto.
Superado em parte: o roteiro foi escrito para quatro apresentadores. Em 2026-11-29 o usuário
decidiu que Henrique Bonatto será o único apresentador (ver DECISAO_APRESENTADOR_M3.md).
A revisão do roteiro para narrativa contínua NÃO foi feita nesta missão.
As seções 2 a 8 da preparação (guia de relacionamentos, banco de perguntas, divisão entre
apresentadores, checklist) foram entregues apenas no chat e não estão versionadas; a proposta
de divisão entre quatro integrantes está DESCONSIDERADA.
-->

# Preparação para ensaio e defesa — Milestone 3

## 1. Roteiro de fala

### Slide 01 · Rede de Apoio a Cuidadores de Idosos (0:30)
FALA:
Boa tarde, professor. Nós somos a equipe do Rede de Apoio a Cuidadores de Idosos. Na Milestone 2, apresentamos o protótipo e a modelagem a partir de uma rede de cuidado fictícia, a de Dona Helena. Hoje, na Milestone 3, o foco é o banco de dados: vamos mostrar como as necessidades dessa rede viraram tabelas, chaves e restrições. Lembrando que o aplicativo ainda não está implementado; o que apresentamos é a modelagem.
FIM

### Slide 02 · Quem constrói o Rede de Apoio (0:30)
FALA:
A equipe é formada por Kauã Fernandes, Ruan Nogueira, David Balbino e Henrique Bonatto. Na Milestone 2, organizamos o trabalho em quatro frentes: controle e rastreabilidade, organização operacional, rede e apoio, e registros e saúde. Essas frentes continuam aparecendo ao longo da apresentação, cada uma ligada a uma parte do banco. Agora vamos voltar para a rede de Dona Helena.
FIM

### Slide 03 · O problema (0:50)
FALA:
Dona Helena é atendida por uma rede de cuidado fictícia. A Ana é a Familiar Principal; o Bruno e a Carla são familiares de apoio. O Bruno tem um plantão às duas da tarde e surge um imprevisto. Para a Carla assumir sem que nada se perca, o sistema precisa responder três perguntas. Quem assume o plantão, e com que vínculo na rede? Quando a troca foi pedida, aceita e registrada? E o que foi feito com Dona Helena, e quem registrou? Na Milestone 2 mostramos as telas e a UML que respondem a isso. Agora vamos mostrar onde essas respostas ficam guardadas e quais regras a própria estrutura do banco impõe.
FIM

### Slide 04 · Do requisito ao dado (0:50)
FALA:
Essas perguntas se transformam em cinco recortes de um único modelo. O A responde quem faz parte da rede e com qual papel. O B organiza plantões e trocas. O domínio C ficou grande, então dividimos em dois recortes: C1 para medicação e programação, e C2 para diário, consultas e anexos. E o D é transversal: auditoria, entrega técnica de avisos e idempotência servem a todos os outros. É importante dizer que não são cinco sistemas separados. É um único esquema, e esses recortes são só a forma de explicar por partes.
FIM

### Slide 05 · Modelo relacional completo (1:00)
FALA:
Tudo o que a rede de Dona Helena precisa guardar está neste modelo físico, exportado direto do MySQL Workbench. A ideia aqui não é ler as colunas, é mostrar a escala. São 34 tabelas e 305 colunas. Temos 34 chaves primárias, uma por tabela, e 79 chaves estrangeiras ligando as tabelas entre si. Além disso, são 50 restrições CHECK, que limitam valores, e 44 restrições UNIQUE além das chaves primárias, que impedem duplicidades. O mesmo modelo tem seis diagramas nativos no Workbench: um geral e cinco por tema, que deixamos na reserva caso o senhor queira ver algum em detalhe. Esses números vêm do SQL consolidado e foram conferidos de novo no dicionário de dados físico. A partir de agora, vamos recorte por recorte, começando por quem faz parte da rede.
FIM

### Slide 06 · A · Identidade e rede (1:15)
FALA:
Começando por quem faz parte da rede. Dona Helena é um registro na tabela pessoa_idosa. A tabela rede_cuidado aponta para ela pela coluna pessoa_idosa_id, e a restrição UNIQUE chamada uq_rede_idoso_v1 garante que, nesta versão, cada pessoa idosa tenha no máximo uma rede. Como o perfil pode ser cadastrado antes da rede existir, a cardinalidade é de um para zero ou um. Ana, Bruno e Carla entram na tabela membro_rede, cada um ligado à rede, e uma rede pode ter vários membros. Os papéis ficam em atribuicao_papel_familiar. A chave estrangeira dessa tabela é composta por rede_id, membro_id e categoria_exigida, e isso obriga que o membro seja da categoria FAMILIAR. Por fim, a UNIQUE uq_papel_principal_rede impede que a mesma rede tenha dois Familiares Principais ativos. Só que o banco garante no máximo um; garantir que exista pelo menos um, e pelo menos um Profissional da Saúde, é responsabilidade da aplicação, na transação que cria a rede.
FIM

### Slide 07 · B · Plantões e trocas (1:15)
FALA:
Com a rede formada, vem a escala. O Bruno é responsável por um plantão. Na tabela plantao, a chave estrangeira composta por rede_id e membro_responsavel_id aponta para membro_rede, onde a UNIQUE uq_membro_escopo garante esse par. Um membro pode ser responsável por vários plantões. Quando surge o imprevisto, o Bruno cria uma solicitacao_troca_plantao para a Carla. Essa tabela guarda três papéis: quem pede, quem recebe o pedido e, quando houver resposta, quem respondeu, que por isso é opcional. Todas essas referências destacadas repetem o rede_id. Na prática, isso significa que uma troca da rede de Dona Helena não consegue apontar para um plantão ou um membro de outra rede. Agora, um cuidado: o banco garante a integridade das referências, mas não decide se a Carla pode aceitar. Essa autorização, o conflito de versão do plantão e o aviso N01 são regras do serviço.
FIM

### Slide 08 · C1 · Medicação e programação (1:15)
FALA:
Enquanto a troca acontece, a rotina de Dona Helena continua. Ela tem um medicamento, que tem um regime de posologia, e esse regime pode ter versões, controladas pela UNIQUE uq_regime_versao. Cada regime tem horários. O que está planejado vira uma ocorrencia_programada. O CHECK ck_ocorrencia_origem exige que cada ocorrência tenha exatamente uma origem: ou uma tarefa, ou um horário de medicamento. Por isso as duas colunas de origem aceitam nulo, mas nunca ao mesmo tempo. O que foi realmente administrado fica em administracao_medicamento. A UNIQUE uq_administracao_ocorrencia_v1 impede duas administrações para a mesma ocorrência. E a administração também pode existir sem ocorrência: é a administração avulsa, quando autorizada. Um ponto importante: se uma ocorrência não tem administração registrada, isso não prova que o cuidado foi omitido; só mostra que nada foi registrado.
FIM

### Slide 09 · C2 · Diário, consultas e anexos (1:15)
FALA:
Além da medicação, a rede registra o dia a dia. Quando a Carla assume, ela registra o que aconteceu com Dona Helena em registro_cuidado, que pode ser diário, sintoma ou intercorrência. Se alguém errar, o original não é editado. Cria-se uma correcao_registro_cuidado ligada a ele, com número de versão, justificativa e autor. A UNIQUE formada por rede_id, registro_id e numero_versao impede duas correções com o mesmo número de versão. Consultas e administrações têm correções próprias, que deixamos fora do desenho. Documentos e imagens ficam em anexo. Cada anexo tem três chaves estrangeiras possíveis: para um registro, uma consulta ou uma administração. E o CHECK ck_anexo_pai exige que exatamente uma delas esteja preenchida. Vale deixar claro: o modelo permite preservar o original, mas o SQL sozinho não impede alguém de editar ou apagar; isso fica a cargo da aplicação.
FIM

### Slide 10 · D · Governança e rastreabilidade (1:00)
FALA:
Por fim, o que atravessa tudo. Quando a Carla aceita a troca ou registra um cuidado, alguém precisa saber quem fez o quê. A auditoria guarda o autor da ação, a rede, a pessoa idosa e o resultado, inclusive acessos negados; essas três referências são opcionais. A entrega técnica de notificações exige rede e destinatário, e a UNIQUE dessa tabela impede entregar o mesmo evento duas vezes para a mesma pessoa. A idempotência exige rede e autor, e a UNIQUE com a chave do cliente impede que um comando repetido, como um clique duplo, gere dois resultados. Repare que cada linha é uma chave estrangeira própria e que não existe ligação entre as três tabelas. E a entrega técnica não é uma central de notificações: os avisos aparecem como retorno nas telas.
FIM

### Slide 11 · Integridade estrutural × comportamento (1:00)
FALA:
Antes de confiar na troca do Bruno e da Carla, precisamos separar o que o banco comprova do que ele não comprova. Do lado estrutural, o SQL foi importado de verdade num MySQL 8.4.11 descartável, e oito testes negativos confirmaram que o banco rejeita violações de UNIQUE, de chave estrangeira e de CHECK. Depois, o modelo do Workbench foi reaberto e comparado com o SQL, sem diferenças nas 79 chaves estrangeiras. Essas evidências são de outubro e não foram refeitas para esta apresentação. Do outro lado ficam as regras da aplicação: autorização por papel e vínculo, a criação da rede com Principal e Profissional na mesma transação, a preservação dos originais e o tratamento de comandos repetidos.
FIM

### Slide 12 · Do requisito à tabela (0:45)
FALA:
Para mostrar que as tabelas não surgiram do nada, seguimos a troca do Bruno de ponta a ponta. O requisito RF09 dá origem às histórias US-012 e US-013, solicitar e responder troca. Elas viram os casos de uso U-16 e U-17, que usam a classe SolicitacaoTrocaPlantao, gravada na tabela solicitacao_troca_plantao. Embaixo de cada ligação está a natureza do vínculo. E a ligação direta do requisito com a tabela vem de uma análise que ainda não foi incorporada. Nenhuma cadeia está homologada.
FIM

### Slide 13 · Métricas do processo (1:00)
FALA:
Sobre o processo: usamos o GitLab institucional com Kanban. Na coleta de 28 de novembro, havia 24 issues da Milestone 3, e 19 estavam com a label workflow::Closed. Mas a label não fecha a issue. Pelas Diretrizes, o Throughput conta o fechamento nativo, e nenhuma issue tinha sido fechada ainda, porque o fechamento acontece depois da validação, por exemplo na monitoria. Por isso o Throughput ficou em zero, e o Lead Time e o Cycle Time oficiais ainda não podem ser calculados. O WIP, que é o trabalho em andamento, era de uma issue no momento da coleta, e chegou a cinco no máximo. Esses números serão atualizados antes da apresentação.
FIM

### Slide 14 · Dificuldades e aprendizados (0:50)
FALA:
As principais dificuldades foram traduzir regras de negócio em restrições do banco, decidir usar rede_id nas chaves estrangeiras compostas dos vínculos de contexto, corrigir cardinalidades entre a UML, o EER e o SQL, entender que uma classe de domínio não corresponde a uma tabela uma a uma e deixar claro o que o banco garante e o que fica com a aplicação. [ESPAÇO RESERVADO: cada integrante completa aqui, com suas próprias palavras, o que aprendeu. Não preencher em nome da equipe.]
FIM

### Slide 15 · Encerramento (0:30)
FALA:
Voltando à história: o Bruno pediu a troca, a Carla assumiu depois da validação, e tudo o que aconteceu com Dona Helena continua registrado, com autoria e sem apagar o original. A modelagem organiza o cuidado em rede e é a base para uma implementação futura. Obrigado, e ficamos à disposição para perguntas.
FIM
