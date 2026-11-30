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
├── src/
│   ├── template.html      estrutura da página
│   ├── portal.css         identidade (azul-petróleo #00567c, âmbar = candidato), claro/escuro, responsivo, impressão
│   ├── portal.js          roteamento, busca, visualizador, vistas interativas (sem dependências)
│   ├── catalogo.py        metadados dos 33 artefatos da central de diagramas
│   ├── data/clg_c_extraido.json   dados do CL-G candidato (16 classes, 18 associações)
│   └── fonts/             Geist e Geist Mono (SIL OFL 1.1, ver OFL-Geist.txt)
├── dist/rede-de-apoio-portal.html   saída gerada (versionada para uso offline)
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

```bash
python3 entrega/m3-final-2026/portal/build_portal.py
```

Dependências: `markdown-it-py`, `PyYAML`, `Pygments`, `beautifulsoup4`, `lxml` e `Pillow`.

A geração é determinística quanto ao conteúdo; o carimbo de data no rodapé da navegação muda a cada build.

## Manter

| Mudança | O que fazer |
|---|---|
| Texto do documento | Editar `projeto.md` e rodar o build |
| Novo diagrama ou nova versão | Exportar para `img/`, ajustar a entrada em `src/catalogo.py` (com `historico` para a versão anterior) e rodar o build |
| CL-G candidato alterado no Figma | Atualizar `src/data/clg_c_extraido.json` (extração somente leitura do frame) e rodar o build. As conferências de multiplicidade e de roteamento indicam divergências |
| Banco | Atualizar `estrutura_fisica_v1_1.json` e o SQL da V1.1. O build recalcula contagens, cardinalidades e DDL |
| Métricas | Só a partir de um novo JSON consolidado (exige nova coleta autorizada) |

## Publicação na web (Vercel)

O build gera também `web/`, a versão para hospedagem. A pasta não é versionada.

**Conteúdo:**
- `index.html` (cerca de 2,4 MB, comprimido pelo servidor);
- `assets/`, com 145 diagramas e imagens com o hash do conteúdo no nome, baixados só quando abertos;
- `vercel.json`, com:
  - `Cache-Control: public, max-age=31536000, immutable` só em `assets/` (nomes com o hash SHA-256 do conteúdo, então um arquivo alterado ganha outro nome);
  - em todas as rotas: `Content-Security-Policy` (só a própria origem, com `data:` e `blob:`), `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy` e `Permissions-Policy`.
- **Cache do `index.html`:** fica no padrão da Vercel (revalidado), então uma nova publicação aparece de imediato.

**Comportamento:** o conteúdo e o funcionamento são os mesmos do arquivo offline.

**Publicar**, só depois do merge do PR #140:

```bash
python3 entrega/m3-final-2026/portal/build_portal.py
cd entrega/m3-final-2026/portal/web
npx vercel login                 # uma vez, feito pelo titular da conta
npx vercel deploy --prod         # cria ou atualiza o projeto estático
npx vercel domains add documentacao.rede-de-apoio.kauadev.net.br
```

**DNS na Cloudflare:**
- **Registro:** `CNAME documentacao.rede-de-apoio` → `cname.vercel-dns.com`.
- **Proxy:** desligado (nuvem cinza). A Vercel emite o certificado do subdomínio, inclusive em dois níveis, sem plano pago da Cloudflare.
- **Sem acento:** use o nome sem acento. `documentação` viraria um endereço codificado (punycode).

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
