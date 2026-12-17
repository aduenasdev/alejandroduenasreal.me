import { defineCollection } from 'astro:content';
import { z } from 'astro/zod';
import { glob } from 'astro/loaders';

const blog = defineCollection({
  // Los ficheros que empiezan por «_» no se publican
  loader: glob({ base: './src/content/blog', pattern: '**/[^_]*.md' }),
  schema: ({ image }) =>
    z.object({
      titulo: z.string().max(90),
      descripcion: z.string().max(160),
      fecha: z.coerce.date(),
      actualizada: z.coerce.date().optional(), // si se corrige después de publicarla
      slug: z.string().regex(/^[a-z0-9-]+$/), // la URL: /blog/<slug>/
      tipo: z.enum(['guia', 'opinion', 'analisis', 'caso']).default('opinion'),
      serie: z.string().optional(), // p. ej. «Agentes en producción»
      portada: image().optional(), // ilustración risográfica
      portadaAlt: z.string().optional(),
      etiquetas: z.array(z.string()).default([]),
      cierre: z.string().max(200).optional(), // la frase de la llamada final; sin ella, «¿Te ha servido?»
      borrador: z.boolean().default(false),
    }).refine((d) => !d.portada || Boolean(d.portadaAlt?.trim()), {
      message: 'portadaAlt es obligatorio cuando la nota lleva portada.',
      path: ['portadaAlt'],
    }),
});

export const collections = { blog };
