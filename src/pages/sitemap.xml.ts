// Sitemap del sitio. Comprueba las reglas del blog en cada build.
import type { APIRoute } from 'astro';
import { comprobarReglas, urlEntrada } from '../blog';
import { rutaBlog } from '../i18n';
import { privacidadActualizada } from '../data/privacidad';

export const GET: APIRoute = async ({ site }) => {
  const notas = await comprobarReglas();
  const abs = (p: string) => new URL(p, site).href;
  const dia = (d: Date) => d.toISOString().slice(0, 10);
  const hoy = dia(new Date());
  const urls: { loc: string; lastmod: string }[] = [
    { loc: abs('/'), lastmod: hoy },
    { loc: abs('/como-se-hace/'), lastmod: hoy },
    { loc: abs('/privacidad/'), lastmod: dia(privacidadActualizada) },
  ];
  // El índice del blog solo se indexa si hay alguna nota publicada
  const ultima = (e: (typeof notas)[number]) => e.data.actualizada ?? e.data.fecha;
  if (notas.length) urls.push({ loc: abs(rutaBlog), lastmod: dia(new Date(Math.max(...notas.map((e) => ultima(e).valueOf())))) });
  for (const e of notas) urls.push({ loc: abs(urlEntrada(e)), lastmod: dia(ultima(e)) });
  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.map((u) => `  <url>\n    <loc>${u.loc}</loc>\n    <lastmod>${u.lastmod}</lastmod>\n  </url>`).join('\n')}
</urlset>
`;
  return new Response(xml, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
