# Como fazer um post — Zona Negativa

Guia para colaboradores. Um post = um ficheiro em `posts/` + um card na home.

## Campos-chave
- **titulo** — título do post, curto e forte
- **subtitulo** — linha de apoio, uma frase
- **texto** — corpo do post
- **foto de cabeçalho** — capa escura monocromática
- **categoria** — da lista oficial
- **slug** — nome do ficheiro, minúsculas com hífens (ex.: `meu-post.html`)
- **data** — AAAA-MM-DD
- **categorias** — da lista oficial (ver página de controle)
- **autor** — quem assina
- **capa** — imagem em `assets/`, escura e monocromática
- **conteudo** — texto em parágrafos `<p>...</p>`

## Passo a passo
1. Copia `templates/blog-post-padrao.html` para `posts/<slug>.html`
2. Preenche os campos `{{...}}`
3. Coloca a capa em `assets/`
4. Adiciona o card fita na home (`index.html`)
5. Commit + push — o site atualiza sozinho

## Regras da casa
- Tudo monocromático, negativo de filme
- Título branco sobre foto escura
- Sem resumo na home, só foto + título

## Por e-mail (colaboradores)
Envia o texto com assunto `para o blog: categoria — título`. A revisão é a cada 12h, com correção só gramatical; remetente não aprovado vira rascunho para aprovação.
