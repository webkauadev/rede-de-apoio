# PROJETO DE SOFTWARE

## *Stakeholders*
|NOME|CARGO|E-MAIL|
|:---|:---|:---|
|Gilberto Silva|Professor|[contato institucional omitido na cópia pública]|


# Sumário

* [RESUMO DO PROJETO](#resumo-do-projeto)
* [INTRODUÇÃO](#introdução)
  * [PROPÓSITO DESTE DOCUMENTO](#propósito-deste-documento)
  * [CONCEPÇÃO DO SISTEMA](#concepção-do-sistema)
* [DESCRIÇÃO GERAL](#descrição-geral)
  * [USUÁRIOS DO SISTEMA](#usuários-do-sistema)
  * [ABRANGÊNCIA E SISTEMAS SIMILARES](#abrangência-e-sistemas-similares)
  * [SUPOSIÇÕES E DEPENDÊNCIAS](#suposições-e-dependências)
* [ESTUDO DE VIABILIDADE](#estudo-de-viabilidade)
* [METODOLOGIA ADOTADA NO DESENVOLVIMENTO](#metodologia-adotada-no-desenvolvimento)
* [REQUISITOS DO SOFTWARE](#requisitos-do-software)
  * [REQUISITOS FUNCIONAIS](#requisitos-funcionais)
  * [REQUISITOS NÃO FUNCIONAIS](#requisitos-não-funcionais)
* [PROTOTIPAGEM](#prototipagem)
* [DIAGRAMA DE ATIVIDADES](#diagrama-de-atividades)
* [DIAGRAMA DE SEQUÊNCIA](#diagrama-de-sequência)
* [DIAGRAMA DE CLASSES](#diagrama-de-classes)
* [DIAGRAMA DE CASOS DE USO](#diagrama-de-casos-de-uso)
  * [ESPECIFICAÇÃO DOS CASOS DE USO](#descrição--especificação-dos-casos-de-uso)
* [REFERÊNCIAS](#referências)


# RESUMO DO PROJETO

|ITEM|DETALHES|
|:---|:---|
|NOME| DoaÍ |
|MENBROS DO PROJETO| Gabriel H. N. Ciconello, Leonardo P. M. Ribas e Guilherme G. Dalanhol |
|PRINCIPAL OBJETIVO | O objetivo deste software é ser um marketplace de doações, onde pessoas podem cadastrar itens (como roupas e alimentos) e outras podem manifestar interesse neles. A intenção é criar uma plataforma direta e simples para conectar doadores e interessados, focando na facilidade de uso |
|BENEFÍCIOS ESPERADOS | Atender às necessidades dos usuários principais, que são pessoas de comunidades locais.|
|INÍCIO E TÉRMINO PREVISTOS | 19/08/2025 - 09/12/2025 |


# INTRODUÇÃO
Este projeto tem como objetivo criar um protótipo de um Sistema de Banco de Doações, que funcionará como um marketplace. O sistema é desenvolvido tendo em vista conectar diretamente doadores e interessados, solucionando a dificuldade no escoamento e na busca por itens doados.


## PROPÓSITO DESTE DOCUMENTO
Este documento tem como propósito demonstrar como o projeto como um todo foi criado, para que foi criado e como deve ser utilizado.

## CONCEPÇÃO DO SISTEMA

Métodos utilizados para a obtenção dos requisitos do sistema:
  * Entrevista com o cliente.
  * Pesquisas do layout de marketplace.

# DESCRIÇÃO GERAL


## Usuários do sistema

| USUÁRIO | DESCRIÇÃO |
|:---|:---|
| **Usuário Padrão:** | Doador ou interessado: Pessoa da comunidade local que realiza o cadastro. Este usuário pode atuar tanto como Doador (cadastrando, atualizando e gerenciando seus itens) quanto como Interessado (manifestando interesse, filtrando e acompanhando itens). |
| **Visitante (Não logado):** | Qualquer usuário que pode visitar a página inicial e visualizar a lista de itens disponíveis, sem a necessidade de realizar cadastro ou login. |


### Sistemas similares:
* Marketplace do facebook


## Suposições e dependências

Os usuário poderão acessar a plataforma através de qualquer dispositivel com acesso à internet. Como se trata de uma aplicação web, não há uma configuração mínima específica para visualização. No entanto é recomendado o uso de um computador devido ao layout do site.

# ESTUDO DE VIABILIDADE
O sistema é viável por sua simplicidade e foco na facilidade de uso, o que permite sua rápida adoção e capacidade de adaptação para diferentes comunidades locais. O Sistema de Banco de Doações é uma forma prática de conectar diretamente doadores e interessados, otimizando o processo de doação e solucionando a dificuldade no escoamento e na busca por itens.

# Metodologia Adotada no Desenvolvimento
Utilizamos um modelo de desenvolvimento  Kanban, com acompanhamento do progresso do projeto por meio da análise de Throughput, Lead Time e Cycle Time. Além disso, utilizamos o Figma para criar o protótipo do site.

# Requisitos do Software

A especificação dos requisitos deste documento deve seguir as recomendações da norma IEEE Std-830-1998, levando em conta as recomentações do documento de [características dos requisitos](caracteristicas_requisitos.md).

### Requisitos Funcionais

A tabela a seguir contém a relação completa dos Requisitos Funcionais elicitados:

| IDENTIFICADOR | NOME | DESCRIÇÃO | PRIORIDADE |
| :--- | :--- | :--- | :--- |
| **RF-001** | Cadastro | O sistema deve permitir o cadastro do usuário com nome, e-mail, CPF e cidade onde reside. | Essencial |
| **RF-002** | Login | O sistema deve permitir que o usuário entre com a conta que criou. | Essencial |


## Requisitos Não Funcionais
A tabela a seguir contém a relação dos Requisitos Não-Funcionais elicitados:

| IDENTIFICADOR | NOME | DESCRIÇÃO |
:---|:---|:---|
| RNF-001 | Usabilidade | O sistema deve ser intuitivo e fácil de usar, permitindo que usuários com pouca experiência tecnológica possam cadastrar, pesquisar e manifestar interesse em itens sem dificuldades. |
| RNF-002 | Desempenho | O tempo de carregamento das páginas, especialmente a lista de itens, não deve exceder 3 segundos, mesmo com um grande volume de fotos e informações. |
| RNF-003 | Compatibilidade | O sistema deve ser compatível com os principais navegadores de internet e ter uma interface responsiva que funcione bem em dispositivos móveis, como smartphones e tablets. |
| RNF-004 | Segurança | O sistema deve garantir a segurança dos dados pessoais dos usuários, como e-mail e CPF, utilizando criptografia e protegendo contra acessos não autorizados. As senhas devem ser armazenadas de forma segura. |


## User Story
## Apresentar conforme foi feito na disciplina


# Prototipagem
link figma

## Fluxo Completo Protótipo



[ [INÍCIO](#projeto-de-software) ]

# Diagrama lógico do Banco de Dados (DER)

link do dump 

# Diagrama de Atividades


# Diagrama de Sequência


# Diagrama de Classes


# Diagrama de Casos de Uso

# Todos da disciplina de engenharia 


## Descrição / Especificação dos Casos de Uso

### UC-01 - Realizar Cadastro

|UC-01 - Realizar Cadastro|
|:---|
|*Descrição/Objetivo:* O caso de uso inicia-se quando uma pessoa deseja se cadastrar na plataforma para utilizar os serviços.|
|*Atores:* *Usuário*|
|*Pré-condições:* Usuário não deve estar logado no sistema.|
|*Pós-condições:* Usuário cadastrado com sucesso e apto a realizar login.|
|*FLUXO PRINCIPAL / BÁSICO:*|
|1. Usuário acessa a opção de "Cadastrar-se" na tela inicial.|
|2. O sistema solicita informações pessoais (Nome completo, e-mail, CPF, Cidade e senha).|
|3. Usuário preenche os dados solicitados.|
|4. Usuário confirma o envio do formulário.|
|5. O sistema valida se o e-mail e CPF são válidos e únicos.|
|6. O sistema armazena os dados e confirma a criação da conta.|
|7. Cadastro finalizado com sucesso e usuário redirecionado para o login.|
|*FLUXOS ALTERNATIVOS / EXCEÇÕES:*|
|*A1: Dados obrigatórios ausentes:*|
|1. Se o usuário deixar campos em branco, o sistema exibe um alerta.|
|2. Usuário preenche os campos faltantes e reenvia.|
|3. O sistema retorna ao passo 5.|
|*A2: Usuário já existente:*|
|1. Se o CPF ou e-mail já constarem no banco de dados, o sistema notifica o usuário.|
|2. O sistema sugere a recuperação de senha ou login.|



[ [INÍCIO](#projeto-de-software) ]

# REFERÊNCIAS

Esta subseção apresenta as referências aos documentos que utilizamos no auxílio à construção deste documento.
* [UML](https://www.omg.org/spec/UML/2.5/About-UML/)
* [Práticas para Especificação de Requisitos IEEE-830](https://ieeexplore.ieee.org/document/720574)