# Portal da documentação acadêmica — Rede de Apoio (Rodada 5)

Portal HTML **autocontido** com os 25 capítulos de [`projeto.md`](../projeto.md) e cinco áreas de consulta interativa:
- central de diagramas;
- banco de dados;
- rastreabilidade;
- protótipo;
- métricas.

É **candidato**, na branch do PR #140 (Draft): não é aprovação coletiva, validação da cliente nem homologação docente.

## Usar

Abra [`dist/rede-de-apoio-portal.html`](dist/rede-de-apoio-portal.html) diretamente no navegador, com duplo clique; não é preciso servidor.

**Navegadores:** Chrome/Edge 80+, Firefox 113+ e Safari 16.4+, por causa de `DecompressionStream`.

**Funciona offline:**
- fontes Geist, CSS, JavaScript, dados e todos os diagramas estão embutidos no arquivo;
- os SVGs ficam compactados (gzip + base64) e são descompactados sob demanda.

**Exigem internet:** só os links externos (GitHub, Figma). A leitura não depende deles.

### Atalhos

| Ação | Como |
|---|---|
| Busca global | `/` ou o campo do topo. Cobre capítulos, diagramas, tabelas e US; ignora acentos. `Enter` abre a página com todos os resultados |
| Zoom no visualizador | Roda do mouse, botões `−`/`+` ou teclas `+`/`−` |
| Panorâmica | Arrastar, ou setas do teclado |
| Ajustar à área | `0` ou o botão "Ajustar". "100%" e "Restaurar" também estão disponíveis |
| Tela cheia e download | Botões do visualizador. O download entrega o arquivo embutido |
| Impressão | Botão de impressora. Na página inicial imprime o documento inteiro; num capítulo, só o capítulo |
| Modo claro/escuro | Botão de sol/lua. Segue a preferência do sistema na primeira visita |

## Arquitetura

```
portal/
├── build_portal.py        gerador (Python 3.10+, sem rede)
├── verificar_build.py     verificações do build (equivalência, integridade, segurança, privacidade)
├── requirements.txt       versões testadas das dependências
├── AUDITORIA_WEB.md       achados WEB-AUD-001 a 007, testes e condições de aceite
├── src/
│   ├── template.html      estrutura da página
│   ├── portal.css         identidade (azul-petróleo #00567c, âmbar = candidato), claro/escuro, responsivo, impressão
│   ├── portal.js          roteamento, busca, visualizador, vistas interativas (sem dependências)
│   ├── catalogo.py        metadados dos 33 artefatos da central de diagramas
│   ├── data/clg_c_extraido.json   dados do CL-G candidato (16 classes, 18 associações)
│   └── fonts/             Geist e Geist Mono (SIL OFL 1.1, ver OFL-Geist.txt)
├── dist/rede-de-apoio-portal.html   saída offline gerada (versionada)
├── web/                   saída para hospedagem (gerada, ignorada pelo Git)
└── evidencias/            capturas dos testes em navegador
```

### Fontes de cada parte

Nenhum texto do documento é mantido em duplicidade.

| Parte | Fonte |
|---|---|
| Identificação e 25 capítulos | `projeto.md`. Markdown convertido com markdown-it-py; âncoras com o mesmo algoritmo do GitHub, então os links internos do documento funcionam no portal |
| Diagramas | `img/**`. SVG quando existe; PNG quando é o único formato |
| Banco interativo | `entrega/sql-eer/v1-1-candidata-mig01/estrutura_fisica_v1_1.json` e o DDL de `01_schema_completo_v1_1_candidata.sql` |
| Domínios das tabelas | Vistas temáticas do Workbench (seção 16.2) |
| Regras × garantia estrutural | `MATRIZ_RASTREABILIDADE_TECNICA.md`, seção 6 |
| Rastreabilidade | `MATRIZ_RASTREABILIDADE_TECNICA.md` §3, mais os índices de requisitos e US, `ACCEPTANCE_CRITERIA_DRAFT.yaml` (125 aprovados) e `ACCEPTANCE_CRITERIA.yaml` (3 complementares) |
| Domínio do caso de uso | `projeto.md` §22.4 |
| Protótipo | `img/prototipo/candidato-4p4/` (17 telas e 32 estados), mais §15.7.2 (jornadas) e §22.5 (tela × US) |
| Métricas | `acervo/08-metricas/METRICAS_CONSOLIDADAS_SEMESTRE.json`, sem recálculo nem nova coleta |

### Destaques visuais

- **Versão candidata:** blocos com o rótulo "Versão candidata" (âmbar).
- **Registros históricos:** rótulo "Registro histórico".
- **Pendências:** os blocos 🚧 têm destaque próprio.

## Diagramas: estratégia por artefato

**33 artefatos atuais.** Versões históricas e originais protegidos aparecem no histórico de cada artefato e não são contados à parte.

| Estratégia | Artefatos | Justificativa |
|---|---|---|
| **A — reutilização vetorial** | AT-G, UC-G, SQ-G, DB-G, EER-G, UC-01, UC-02, UC-03, CL-01, CL-02, CL-03, SQ-01, SQ-02, SQ-03, SQ-IDEM, MT-01–MT-04, DB-A, DB-B, DB-C1, DB-C2, DB-D (24) | Exportações já auditadas individualmente (`AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md`) e corrigidas. Redesenhar não traria ganho de legibilidade e abriria risco de mudança semântica |
| **A + B — CL-G** | SVG reutilizado e vista interativa reconstruída | 16 classes e 18 associações com estrutura regular, extraídas do frame candidato `8121:3326`. A reconstrução permite selecionar classes, destacar associações e consultar multiplicidades e papéis |
| **B — reconstrução programática** | DB-V11: explorador do modelo físico completo | Derivado dos dados do MySQL. Para cada tabela, desenha as tabelas pai e filhas, as FKs com cardinalidade física, PK/FK/UQ e o painel de restrições, índices e DDL. Ganho concreto: as 81 relações ficam navegáveis e legíveis tabela a tabela, o que a vista geral densa não permite |
| **C — visualização nativa preservada** | Site Map; seis vistas EER V1.1 do Workbench (EER-V11-G, -A, -B, -C1, -C2, -D) | Fontes técnicas nativas, mantidas como exportadas, com zoom |

**Conferências automáticas na geração** (o build falha se alguma não passar):
- **Documento:** 25 capítulos.
- **Banco:** 34 tabelas, 310 colunas, 81 FKs, 56 CHECKs e 156 índices; DDL encontrado para todas as tabelas.
- **Rastreabilidade:** 30 RF, 3 RNF, 36 US, 125 critérios aprovados, 3 complementares e 36 linhas da matriz.
- **CL-G interativo:** 16 classes e 18 associações; as 36 multiplicidades iguais às do frame candidato; nenhum conector atravessando uma classe que não seja extremo da associação.
- **Protótipo:** 17 telas base e 32 estados.
- **Catálogo:** IDs únicos.

## Gerar de novo

Ambiente virtual com as versões testadas (`requirements.txt`, Python 3.12):

```bash
cd entrega/m3-final-2026/portal
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python build_portal.py        # gera dist/ (offline) e web/ (hospedagem)
python verificar_build.py     # verificações; sai com erro se alguma falhar
```

Se as dependências já estiverem instaladas no sistema, `python3 build_portal.py` funciona direto, sem o venv.

A geração é determinística quanto ao conteúdo; o carimbo de data no rodapé da navegação muda a cada build.

### O que o build recusa

O build interrompe a geração quando encontra:
- `<script>`, `<iframe>`, `<object>`, `<embed>`, `<style>`, `<form>`, `<base>`, `<meta>` ou `<link>` no HTML gerado do Markdown;
- atributos de evento (`on…`) ou URLs `javascript:`, `vbscript:` e `data:text`;
- SVG com script, `foreignObject`, eventos ou referência externa.

Os dados JSON embutidos têm `<`, `>`, `&`, U+2028 e U+2029 escapados, para que não fechem o `<script>` que os contém.

### O que `verificar_build.py` confere

- **Equivalência offline × web:** dados, busca, HTML dos capítulos e ativos idênticos byte a byte.
- **Contagens:** 25 capítulos e 33 diagramas.
- **Ativos web:** nomes com SHA-256 integral, referências existentes e nenhum órfão.
- **Versão web:** nenhum script inline executável; CSP sem `unsafe-inline` em `script-src`.
- **Ambas as versões:** sem eventos inline, URLs `javascript:` nem recursos externos carregados.
- **Privacidade:** relatório de e-mails, telefones, CPF, credenciais, caminhos locais, nomes reais, chaves do Figma e hosts linkados.

## Manter

| Mudança | O que fazer |
|---|---|
| Texto do documento | Editar `projeto.md` e rodar o build |
| Novo diagrama ou nova versão | Exportar para `img/`, ajustar a entrada em `src/catalogo.py` (com `historico` para a versão anterior) e rodar o build |
| CL-G candidato alterado no Figma | Atualizar `src/data/clg_c_extraido.json` (extração somente leitura do frame) e rodar o build. As conferências de multiplicidade e de roteamento indicam divergências |
| Banco | Atualizar `estrutura_fisica_v1_1.json` e o SQL da V1.1. O build recalcula contagens, cardinalidades e DDL |
| Métricas | Só a partir de um novo JSON consolidado (exige nova coleta autorizada) |

## Publicação na web (Vercel)

O build gera `web/`, a versão para hospedagem. A pasta não é versionada; é regenerada a cada build.

**Conteúdo:**
- `index.html` (cerca de 2,5 MB): o mesmo conteúdo do portal offline, com os dados em blocos JSON não executáveis.
- `assets/app.<sha256>.js`: o JavaScript, servido como arquivo próprio.
- `assets/<sha256>.<ext>`: 145 diagramas e imagens, nomeados pelo SHA-256 integral do conteúdo e baixados só quando abertos.
- `vercel.json`, com:
  - `Cache-Control: public, max-age=31536000, immutable` só em `assets/`. Como o nome é o hash do conteúdo, um arquivo alterado ganha outro nome, e o cache nunca serve versão antiga;
  - `index.html` sem cabeçalho de cache próprio (padrão da Vercel, revalidado), então uma nova publicação aparece de imediato;
  - `Content-Security-Policy` em todas as rotas, detalhada abaixo;
  - `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin` e `Permissions-Policy` (câmera, microfone, geolocalização, pagamento e USB desligados).

**Política de segurança de conteúdo (CSP):**
- `script-src 'self'`, sem `unsafe-inline`.
- `style-src 'self' 'unsafe-inline'`, por causa dos estilos inline gerados.
- `img-src` e `font-src` aceitam `data:`; `img-src` aceita também `blob:`.
- `object-src 'none'`, `base-uri 'none'`, `form-action 'none'` e `frame-ancestors 'none'`.

**Versão offline:** continua com script inline, porque precisa abrir sem servidor; não recebe cabeçalhos.

### Fluxo de publicação controlada

Só depois do merge do PR #140 e de autorização expressa. Nenhum passo externo foi executado até agora.

1. **Geração local:** `python build_portal.py`.
2. **Validação do conteúdo:**
   - `python verificar_build.py`, que precisa sair com código 0;
   - revisão do relatório de privacidade (seção 7 de [AUDITORIA_WEB.md](AUDITORIA_WEB.md)).
3. **Projeto Vercel exclusivamente estático:** a partir de `portal/web/`, rodar `npx vercel login` (feito pelo titular da conta) e `npx vercel link`, criando um projeto novo sem framework, sem comando de build e com o diretório atual como saída.
4. **Preview Deployment:**
   - `npx vercel deploy`, sem `--prod`, que gera uma URL de preview;
   - ativar a proteção de acesso dos previews (Vercel Authentication, em *Settings › Deployment Protection*) quando disponível no plano.
5. **Testes na URL de preview:**
   - `curl -I` na página e num arquivo de `assets/`, conferindo os cabeçalhos acima;
   - navegação pelos capítulos, diagramas, banco, rastreabilidade, protótipo e métricas;
   - console sem erros nem violações de CSP;
   - nenhuma requisição externa.
6. **Aprovação humana** do preview.
7. **Produção:** `npx vercel deploy --prod` (ou *Promote to Production* no painel).
8. **Domínio:** `npx vercel domains add documentacao.rede-de-apoio.kauadev.net.br` (ou *Settings › Domains*). A Vercel informa o registro DNS a criar.
9. **DNS na Cloudflare:**
   - criar exatamente o registro que a Vercel mostrar para o domínio. O valor do CNAME é atribuído por projeto e pode diferir de exemplos genéricos, então não deve ser presumido;
   - proxy desligado (nuvem cinza), para a Vercel validar o domínio e emitir o certificado;
   - usar o nome sem acento: `documentação` viraria um endereço punycode.
10. **Verificação final:**
    - aguardar a Vercel marcar o domínio como válido;
    - conferir HTTPS (certificado e redirecionamento de HTTP);
    - repetir os testes do passo 5 no endereço final.

## Testes executados (30/11/2026)

**Ambiente:** Chrome com a página servida em `127.0.0.1` (a extensão de automação bloqueia `file://`).

**Navegação e conteúdo:**
- 25 capítulos carregados pela navegação;
- 534 âncoras internas resolvidas;
- 294 links de ativos válidos;
- 6 rotas de ferramentas.

**Diagramas:** os 33 artefatos abriram no visualizador e as imagens decodificaram. Funcionaram:
- zoom, ajuste, 100% e restaurar;
- arraste;
- tela cheia, com clique real;
- download do arquivo embutido (interceptado, sem gravar arquivo).

**Vistas interativas:**
- **CL-G:** seleção e destaque; nenhum texto transbordando, nenhuma multiplicidade sobreposta, nenhum rótulo sobre classes (medido com `getBBox`).
- **Banco:** seleção de tabela, navegação para tabelas vizinhas, abas, DDL destacado e tooltips das FKs.
- **Rastreabilidade:** filtros e expansão de linhas.
- **Galeria:** ampliação com anterior/próxima.
- **Gráficos:** dados e interação.

**Busca e interface:** busca, inclusive pelo teclado; menu móvel; modo claro e escuro.

**Responsividade:** em 390 px (celular) e 820 px (tablet), nenhum dos 25 capítulos nem das páginas de ferramentas estoura a largura. A 1440 px, o desktop tem três colunas.

**Impressão:** as regras `@media print` foram emuladas na tela, sem abrir o diálogo. No capítulo, imprime só ele; a partir do início, os 25 capítulos, sem navegação e com tabelas expandidas.

**Console e rede:**
- console sem erros;
- rede: só o próprio HTML, `data:` e `blob:`; nenhum recurso externo carregado.

## Limitações

- **Abertura direta do disco:** não foi automatizada aqui, porque a extensão bloqueia `file://` e não havia outro navegador disponível. Mesmo assim, a página não usa servidor nem rede: só `data:` e `blob:`.
- **Tamanho:** cerca de 27 MB, por causa dos diagramas e das capturas embutidas. A primeira abertura pode levar alguns segundos.
- **EER nativos:** as vistas temáticas do Workbench têm o tamanho de página do próprio Workbench, com área em branco. A vista geral é densa e exige zoom; o explorador do banco é a forma recomendada de leitura detalhada.
- **Galeria do protótipo:** mostra capturas estáticas; a interação real só existe no Figma.
- **Links externos:** a origem histórica dos documentos citados (GitHub) e o Figma exigem internet e acesso.
