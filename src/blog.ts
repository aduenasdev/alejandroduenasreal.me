import { getCollection, type CollectionEntry } from 'astro:content';
import { rutaBlog, textos } from './i18n';

export type Entrada = CollectionEntry<'blog'>;
export type Tipo = Entrada['data']['tipo'];

/** Notas publicadas (sin borradores), de la más nueva a la más vieja. */
export const publicadas = async () =>
  (await getCollection('blog', (e) => !e.data.borrador)).sort((a, b) => b.data.fecha.valueOf() - a.data.fecha.valueOf());
export const urlEntrada = (e: Entrada) => `${rutaBlog}${e.data.slug}/`;
export const minutosLectura = (texto = '') => Math.max(1, Math.round(texto.split(/\s+/).filter(Boolean).length / 220));

/** Fecha corta, con año: «23 nov 2026». */
export const fechaCorta = (d: Date) =>
  new Intl.DateTimeFormat(textos.locale, { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' })
    .format(d)
    .replace(/[,.]/g, '');
/** Fecha larga: «23 de noviembre de 2026». */
export const fechaLarga = (d: Date) =>
  new Intl.DateTimeFormat(textos.locale, { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' }).format(d);

/** Color de cada tipo de nota (solo para formas, nunca para texto). */
export const colorTipo: Record<Tipo, string> = { guia: 'var(--ia)', opinion: 'var(--color-senal)', analisis: 'var(--prod)', caso: 'var(--lid)' };
/** Forma de la marca de cada tipo: de noche guía y opinión comparten verde, así que la forma los distingue. */
export const formaTipo: Record<Tipo, string> = {
  guia: 'size-2',
  opinion: 'size-2 rounded-full',
  analisis: 'size-2.5 [clip-path:polygon(50%_0,100%_50%,50%_100%,0_50%)]',
  caso: 'size-2.5 [clip-path:polygon(50%_0,100%_100%,0_100%)]',
};

/** La regla del blog: sin slugs repetidos (si no, el build falla). Puede haber varias notas la misma semana. */
export const comprobarReglas = async () => {
  const todas = await publicadas();
  const slugs = new Set<string>();
  for (const e of todas) {
    if (slugs.has(e.data.slug)) throw new Error(`Blog: el slug «${e.data.slug}» está repetido.`);
    if (e.data.actualizada && e.data.actualizada < e.data.fecha)
      throw new Error(`Blog: «${e.data.slug}» tiene \`actualizada\` anterior a \`fecha\`.`);
    slugs.add(e.data.slug);
  }
  return todas;
};
