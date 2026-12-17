## 1. Página

- [x] 1.1 `src/pages/privacidad.astro`, con cada dato de Cloudflare enlazado a su página (se comprueba contra https://www.cloudflare.com/web-analytics/ y https://developers.cloudflare.com/web-analytics/faq/, leídas el 17-12-2026)
- [x] 1.2 «Nadie más» es cierto (se comprueba en `dist/`: ningún `src` externo; la insignia de GitHub solo existe en los builds de la CI)
- [x] 1.3 Enlace en el pie, con `aria-current` en la propia página (se comprueba en `dist/index.html` y `dist/privacidad/index.html`)
- [x] 1.4 `/privacidad/` en el sitemap con `lastmod` de `src/data/privacidad.ts`

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde; enlaces internos de `dist/` sin rotos
- [x] 2.2 Capturas de `/privacidad/` y `/` a 390, 768 y 1440 px, en noche y en día, sin desbordamiento ni errores de consola
- [x] 2.3 El cambio se archiva en el último commit de este PR antes de abrirlo
