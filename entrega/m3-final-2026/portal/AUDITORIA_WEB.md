# Auditoria da versão web do portal — WEB-02

**Data:** 30/11/2026.

**Base auditada:** `8f405b02aa45d4500d302cd3a41b710f5b51e720` (WEB-01).

**Escopo:** saneamento pré-publicação da versão web (`portal/web/`).

**O que não aconteceu nesta rodada:** deploy, alteração de DNS, merge, mudança em requisitos, regras, SQL, Workbench, Figma, GitLab ou aplicação.

**Natureza:** candidato, na branch do PR #140. Não é homologação acadêmica.

## Resumo

| Achado | Tema | Resultado |
|---|---|---|
| WEB-AUD-001 | DNS | **Corrigido:** o README manda criar o registro que a Vercel informar para o domínio. `cname.vercel-dns.com` foi removido |
| WEB-AUD-002 | Hash dos ativos | **Corrigido:** nomes com SHA-256 integral (64 hex), inclusive o JavaScript |
| WEB-AUD-003 | Segurança | **Corrigido:** travas no build, JSON escapado, rotas robustas e CSP da versão web sem `unsafe-inline` em `script-src`. Detalhes na seção 3 |
| WEB-AUD-004 | Publicação controlada | **Documentado:** fluxo de 10 passos no README. Nenhum passo externo executado |
| WEB-AUD-005 | Reprodutibilidade | **Corrigido:** `requirements.txt` com as versões testadas e instruções de venv |
| WEB-AUD-006 | Evidências | **Este documento**, mais `verificar_build.py` reproduzível |
| WEB-AUD-007 | Privacidade | **Auditado:** nenhuma credencial, contato ou caminho local. Seis pontos dependem de decisão humana (seção 7); nada foi excluído ou alterado nas fontes |

## 1. WEB-AUD-001 — DNS

- **Antes:** o README indicava `CNAME … → cname.vercel-dns.com` como destino definitivo.
- **Agora:**
  - o passo 8 do fluxo associa o domínio ao projeto (`vercel domains add` ou *Settings › Domains*);
  - o passo 9 manda criar na Cloudflare exatamente o registro que a Vercel mostrar, sem presumir o valor, com proxy desligado até a validação;
  - o passo 10 confere o domínio válido e o HTTPS.

## 2. WEB-AUD-002 — Hash dos ativos

- **Nomes:** `assets/<sha256>.<ext>` e `assets/app.<sha256>.js`, com o hash integral do conteúdo.
- **Unicidade:** arquivos de conteúdo idêntico compartilham o mesmo nome. São 148 ativos lógicos em 145 arquivos únicos, mais o JavaScript.
- **Integridade:** `verificar_build.py` recalcula o SHA-256 de cada arquivo e o compara com o nome (`ativos.nome_sha256_integral`). Também confere que os 148 ativos web são idênticos, byte a byte, aos embutidos na versão offline.
- **Referências:** todo ativo referenciado existe, e não há arquivo sem referência (`ativos.referencias_existem`, `ativos.sem_orfaos`).
- **Invalidação de cache:** `immutable` vale só para `assets/`. Conteúdo novo gera nome novo, e o `index.html` (revalidado) passa a apontar para ele.

## 3. WEB-AUD-003 — Segurança

| Superfície | Risco avaliado | Tratamento |
|---|---|---|
| Markdown (`projeto.md`, com `html: true`) | HTML ativo passando para a página | `assert_safe_html` recusa `script`, `iframe`, `object`, `embed`, `style`, `form`, `base`, `meta`, `link`, atributos `on…` e URLs `javascript:`, `vbscript:` e `data:text`. Os 25 capítulos e a identificação passam. A fonte é versionada e mantida pela equipe |
| Links e imagens do Markdown | Destino inesperado | Âncoras internas, ativos embutidos ou GitHub (`target=_blank rel=noopener`). Imagens remotas viram link, não carregamento |
| SVG (32) | Script, `foreignObject`, eventos ou referências externas | `assert_safe_svg` recusa esses casos. Nenhum SVG publicado contém nenhum deles (`svg.sem_conteudo_ativo`). São exibidos por `<img>`, que não executa scripts |
| JSON embutido (dados, busca, ativos) | Fechar o `<script>` ou abrir `<!--` | `json_embed` escapa `<`, `>`, `&`, U+2028 e U+2029 (`json_sem_fechamento_de_script`) |
| `innerHTML` (41 usos em `portal.js`) | XSS por dado externo | Todos os textos de dados passam por `esc()`. Os fragmentos HTML confiáveis (capítulos, SQL do Pygments, SVG do CL-G) são gerados e validados no build. Entradas de quem visita (busca, hash da URL) são escapadas antes de qualquer `innerHTML` |
| Hash da URL | Erro por `%` malformado; seletor CSS com texto da URL | `decodeURIComponent` protegido. A rota de rastreabilidade compara `data-us` sem montar seletor e só abre IDs existentes. Teste com `#/rastreabilidade/%E0%A4%A` e `#/rastreabilidade/x"]`: sem erro |
| CSP da versão web | `unsafe-inline` em `script-src` | O JavaScript virou arquivo próprio (`assets/app.<sha256>.js`); os blocos restantes são `type="application/json"` (dados). Nova CSP: `script-src 'self'`. Regressão completa sem nenhuma violação (seção 6) |
| CSP — estilos | `unsafe-inline` em `style-src` | **Mantido:** estilos e atributos `style` são gerados no build. Risco residual baixo (sem script inline, sem dado de quem visita). Remover exigiria reescrever estilos dinâmicos |
| Versão offline | — | **Arquitetura inalterada:** precisa de script inline para abrir sem servidor e não recebe cabeçalhos. Mudou só o escape do JSON e as proteções de rota, comuns às duas versões |

## 4. WEB-AUD-004 — Publicação controlada

O README ("Fluxo de publicação controlada") descreve:
1. geração local;
2. validação, com `verificar_build.py` e o relatório de privacidade;
3. projeto Vercel estático, sem framework nem build;
4. preview com proteção de acesso quando disponível;
5. testes HTTP, de segurança e de navegação;
6. aprovação humana;
7. produção;
8. domínio;
9. DNS com o registro informado pela Vercel;
10. HTTPS e testes finais.

Nenhum desses passos externos foi executado.

## 5. WEB-AUD-005 — Reprodutibilidade

- **`requirements.txt`:** versões em uso e testadas com Python 3.12.3 — markdown-it-py 3.0.0, mdurl 0.1.2, PyYAML 6.0.1, Pygments 2.17.2, beautifulsoup4 4.12.3, soupsieve 2.5, lxml 5.2.1 e Pillow 10.2.0.
- **Teste sem rede:**
  - venv com `--system-site-packages`;
  - `pip install --no-index --dry-run -r requirements.txt` confirmou que as versões fixadas são as instaladas;
  - build e verificador rodaram no venv com sucesso.
- **Limitação:** a instalação limpa a partir do PyPI (`pip install -r requirements.txt` num venv vazio) não foi executada, porque exigiria rede. O README documenta o procedimento.

## 6. Testes executados

### Automáticos

- **Build:** 25 capítulos, 33 artefatos, banco 34/310/81/56/156, rastreabilidade 30/3/36/125/3. Multiplicidades do CL-G iguais às do frame e nenhum conector atravessando classe.
- **Travas do build:** HTML seguro e SVG sem conteúdo ativo.
- **`verificar_build.py`:** 21 de 21 verificações OK, entre elas:
  - equivalência de dados, busca, HTML e ativos;
  - SHA-256, referências e órfãos;
  - ausência de script inline na web, CSP sem `unsafe-inline` em `script-src`, eventos inline, `javascript:` e recursos externos;
  - privacidade sem credenciais ou caminhos locais.
- **Repositório:** `git diff --check` limpo e validador de contexto sem erro.

### Navegador

**Ambiente:** Chrome, com `web/` servida em `127.0.0.1` por um servidor que aplica exatamente os cabeçalhos do `vercel.json`.

**Versão web, sob a CSP nova:**
- o JavaScript externo carrega;
- 25 de 25 capítulos e 33 de 33 diagramas;
- CL-G: seleção destaca 9 associações de MembroRede;
- download entrega `assets/<sha256>.svg`;
- banco com DDL e navegação entre tabelas;
- rastreabilidade expande US-012; hash malformado e seletor injetado sem erro;
- galeria e lightbox; métricas (14 barras); busca; tema;
- nenhuma violação de CSP, console sem erros e nenhuma requisição externa.

**Responsividade** (servidor sem cabeçalhos, porque `X-Frame-Options: DENY` bloqueia corretamente os iframes do teste): 390 px e 820 px, sem estouro horizontal nos 25 capítulos nem nas seis páginas de ferramentas; menu móvel ativo.

**Versão offline:** 25 de 25 capítulos, 33 de 33 diagramas a partir dos dados embutidos (`blob:`), banco funcionando, console sem erros.

**Não executado:** abertura direta por `file://`. A extensão de automação bloqueia esse esquema e não há outro navegador no ambiente.

## 7. WEB-AUD-007 — Privacidade (conteúdo destinado à publicação)

**Varredura automática** (`verificar_build.py`, sobre `web/index.html`, SVGs e JavaScript): nenhum e-mail, telefone, CPF, token ou credencial, caminho local ou link de sessão.

**Fora da publicação:** as capturas de `portal/evidencias/` e o HTML privado de ensaio não fazem parte de `web/`.

**Pontos que dependem de autorização humana** (nada foi removido nem alterado nas fontes):

| # | Ocorrência | Onde | Observação |
|---|---|---|---|
| P-1 | Nomes completos dos quatro integrantes | Identificação, capítulos 6, 10, 23 e 24 | Nomes de exibição do GitLab (L35). A publicação aberta exige concordância dos quatro |
| P-2 | Prenome da cliente, "Giulia", sem sobrenome nem contato | Identificação, capítulos 6 e 24 | Identificada na RFP. Confirmar se a menção pública é aceitável |
| P-3 | Métricas e responsabilidades individuais no GitLab (tarefas criadas, atribuídas e movimentadas por integrante) | Capítulos 10 e 23 | Informação de desempenho individual. A página de métricas usa só agregados, mas os capítulos trazem a tabela por integrante |
| P-4 | Trechos e referências de materiais do AVA (Diretrizes GERAIS, cronograma, RFP), menção ao Manual V2 da equipe (não versionado) e identificação do projeto GitLab institucional (`projeto6`, id 492) | Capítulos 7, 9, 10, 23 e 25 | Citações curtas, com fonte. Confirmar se o material da disciplina pode ser exposto publicamente |
| P-5 | Links com as chaves de três arquivos do Figma (`tcyj2fkTXei2CJbqaRxqCp`, `ljFSoPfNcvDgZtdR2sHmti`, `Zd6KzeEU816Hubpjvr9nX3`) | Central de diagramas, galeria e capítulos | O acesso depende das permissões de cada arquivo. Confirmar que nenhum está como "qualquer pessoa com o link" se isso não for desejado |
| P-6 | Avatar do idoso fictício "Clodoaldo" nas capturas do protótipo | Galeria e capítulos 14 e 15 | O documento declara fictícios os dados de pessoas (capítulo 15), mas uma nota de migração do Figma cita "real Clodoaldo image". Confirmar a origem e o direito de uso da imagem |

**Links externos:** `github.com`, `www.figma.com`, `support.caringbridge.org`, `caringvillage.com` e `caregiver.lotsahelpinghands.com` (referências do capítulo 7). Links para o GitHub só funcionam para quem tem acesso ao repositório.

## 8. Limitações

- **Cabeçalhos:** testados num servidor local que reproduz o `vercel.json`, não na Vercel. O passo 5 do fluxo repete o teste no preview.
- **CSP de estilos:** `style-src` mantém `unsafe-inline` (seção 3).
- **Abertura offline:** `file://` sem teste automatizado.
- **Dependências:** instalação limpa pelo PyPI não executada (seção 5).
- **Varredura de privacidade:** é por padrões e por leitura dirigida. Não substitui a revisão humana dos pontos P-1 a P-6.

## 9. Condições de aceite para publicar

1. Merge do PR #140 após aprovação coletiva.
2. Decisão registrada da equipe sobre P-1 a P-6 e, se for o caso, ajuste nas fontes canônicas antes de gerar o build final.
3. `verificar_build.py` com código 0 sobre o build final.
4. Preview aprovado nos testes do passo 5.
5. Autorização expressa para produção, domínio e DNS.
