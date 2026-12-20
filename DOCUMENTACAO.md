# Zona Negativa — documentação

Site estático Cyberpop monocromático, HTML/CSS puro, sem build.
Publicado em https://murcilago.github.io/zona-negativa/ (GitHub Pages, branch `main`, raiz).
Repositório: https://github.com/Murcilago/zona-negativa

## Estrutura
- `index.html` — página principal: papo da zona (player, esquerda), posts (centro), menu + quadrado fotografia (direita)
- Páginas: `sobre.html`, `noticias.html`, `escritos.html`, `critica.html`, `musica.html`, `ufologia.html`, `contato.html`, `fotografia.html`, `conversas.html` (papo da zona), `sci-fi.html`, `poesia.html`, `tecnologia.html`
- `posts/` — um ficheiro HTML por post; `assets/` — capas e áudios; `templates/` — modelo de post
- `posts.json` — índice de posts e categorias; `categorias/README.md` — guia categoria → página → posts
- `feed.xml` — RSS dos posts; `feed.json` — notícias (gerado); `scripts/feed.py` — gerador do feed
- `controle.html` — página de controle (categorias locais + link do tutorial); acesso escondido no "lumaora" do rodapé

## Menu e layout
Menu (alinhado à esquerda, lateral direita): início · sobre · notícias · escritos · crítica · música · ufologia · contato.
Fotografia não está no menu: só pelo quadrado na página principal, que abre `fotografia.html` (mosaico animado, hover zoom, clique amplia).
Papo da zona: caixa pequena à esquerda dos posts na página principal, só título + um player.
Capas dos posts: fita de 110px, foto monocromática, título branco, sem resumo. Texto dos posts justificado.

## Categorias
literatura / notícias e opiniões / ficção, crônicas e devaneios → escritos ·
cinema / séries → crítica · música → música (só Tristania) ·
ufologia → ufologia · sci-fi → sci-fi · poesia → poesia · tecnologia → tecnologia.
Guia completo em `categorias/README.md`.

## Notícias
`noticias.html` mostra cards monocromáticos a partir de `feed.json`.
`scripts/feed.py` busca 24 temas no Google Notícias (assemelhado ao feed do Carlos, não sincronizado com a conta dele)
e o GitHub Actions (`.github/workflows/feed.yml`) regenera `feed.json` a cada 6 horas, sozinho.
Links de feed para amigos no rodapé de Notícias e em Contato: `feed.xml`, `feed.json`, `posts.json`.

## Publicar um post
Ver `COMO-POSTAR.md`. Resumo: copiar `templates/blog-post-padrao.html` para `posts/<slug>.html`,
preencher título/subtítulo/capa/categoria/texto/data/autor, adicionar card na home e na página da categoria,
atualizar `posts.json`, `categorias/README.md` e `feed.xml`, commit + push.
Colaboradores também podem enviar por e-mail com assunto `para o blog: categoria — título`
(revisão a cada 12h, correção só gramatical, remetente não aprovado vira rascunho).

## Procedimentos
- Cache: GitHub Pages serve com CDN até ~10 min; versionar `style.css?v=<timestamp>` em todas as páginas a cada mudança visual e verificar ao vivo antes de declarar pronto.
- Nunca publicar música da Demerzel além do que Carlos mandar explicitamente.
- Logotipo: conceitos guardados fora do repo (`workspace/zona-negativa/modelos/`), não usar ainda; direção simples, monocromática, desenhável à mão (loop infinito + livro + yin-yang).
- Código comentado por secções em `style.css` e `scripts/feed.py`; manter elegante, entendível, documentado.
