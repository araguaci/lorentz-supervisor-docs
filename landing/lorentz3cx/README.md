# Landing Lorentz × 3CX — lorentz3cx.com.br

Site **autônomo** (HTML/CSS/JS estático) para divulgação da integração Lorentz Orbitall com central **3CX**.

Conteúdo derivado de `supervisor-docs` (índice, Lorentz Supervisor, Lorentz Cliente / preditivo + 3CX, Lorentz Server).

## Estrutura

```text
landing/lorentz3cx/
  index.html
  orbitall512.ico          # fonte dos favicons (Orbitall)
  lorentz.ico              # logo no header (logo__mark)
  favicon.ico
  favicon-16x16.png
  favicon-32x32.png
  apple-touch-icon.png
  android-chrome-192x192.png
  android-chrome-512x512.png
  site.webmanifest
  robots.txt
  sitemap.xml
  README.md
```

Favicons gerados a partir de `orbitall512.ico` (recorte central 496×496 → PNG/ICO).


Sem build, sem npm — pronto para CDN ou hosting estático.

## Deploy

### Vercel / Netlify / Cloudflare Pages

1. Root do projeto: `supervisor-docs/landing/lorentz3cx`
2. Domínio custom: **lorentz3cx.com.br** (CNAME ou A conforme provedor)
3. HTTPS obrigatório (Let's Encrypt automático)

### Nginx (exemplo)

```nginx
server {
    listen 443 ssl http2;
    server_name lorentz3cx.com.br www.lorentz3cx.com.br;
    root /var/www/lorentz3cx;
    index index.html;
    location / { try_files $uri $uri/ /index.html; }
}
```

### IIS (Windows)

Copiar pasta `lorentz3cx` para o site; binding `lorentz3cx.com.br`; default document `index.html`.

## DNS

| Registro | Destino |
|----------|---------|
| `lorentz3cx.com.br` | IP do host ou CNAME do Pages/Vercel |
| `www` | mesmo destino (opcional redirect → apex) |

## SEO

- `canonical` e Open Graph apontam a `https://lorentz3cx.com.br/`
- `og:image`: `android-chrome-512x512.png` (derivado de `orbitall512.ico`)

## Links oficiais na página

- Documentação: https://github.com/megatronix-lorentz/supervisor3cx
- Megatronix: https://www.megatronix.com.br
- Orbitall: https://orbitall.net.br

## Manutenção

Editar apenas `index.html` para textos e seções. Após alterações, republicar a pasta no host do domínio.

Para sincronizar com o site MkDocs de documentação, este landing é **independente** do `mkdocs build` — não entra em `public/` automaticamente. Opcional: copiar com script de publish se quiser subdomínio no mesmo repo.
