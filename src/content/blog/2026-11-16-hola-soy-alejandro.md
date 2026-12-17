---
titulo: Hola, soy Alejandro. Esto es lo que vas a encontrar aquí
descripcion: Quién soy, hacia dónde voy, cómo leer esta web y las tres reglas con las que escribo una nota cada semana.
fecha: 2026-11-16
slug: hola-soy-alejandro
tipo: opinion
portada: ../../assets/blog/hola-soy-alejandro.webp
portadaAlt: "Ilustración isométrica: un camino de puntos sale de una pequeña estación con un autobús y un tren, sube por tres plataformas escalonadas y llega a un escritorio con una lámpara, un cuaderno abierto y una pila de hojas en blanco."
etiquetas: [presentación, IA en producción, liderazgo, agentes]
cierre: "¿Tu equipo necesita a alguien que lleve la IA a producción sin perder el control?"
borrador: false
---

Durante tres años coordiné a 6 equipos que movían los billetes de más de 45 millones de viajeros al año. Aprendí que
lo difícil casi nunca es la tecnología, sino que todos sepan hacia dónde se va y por qué. Esta web intenta eso mismo
conmigo: que en dos minutos sepas quién soy, qué he hecho y qué quiero hacer ahora.

## Quién soy

Me llamo Alejandro Dueñas Real y construyo software desde 2014. Empecé como desarrollador full-stack y móvil en SITRANS,
en Cuba. De 2021 a 2024 fui Team Leader de Viajando, la plataforma oficial de billetes de autobús y tren del país:
**6 equipos y más de 15 personas** entre desarrollo, QA, soporte y despliegue e infraestructura, coordinados con el
operador y el ministerio.

Después trabajé como independiente para clientes de Estados Unidos, México y Panamá. Entre esos proyectos está
**[FTChart](https://ftchart.com/)**, IA clínica para médicos cuyas respuestas citan la página del historial de la que
salen. Desde 2024 llevo **modelos de lenguaje y agentes a producción**.

## Hacia dónde voy

**Diseñar y operar agentes de IA en producción** y la plataforma que los sostiene: despliegue, observabilidad,
evaluación, guardrails y coste. Y hacerlo al frente de un equipo, que es donde junto las tres capas de mi trayectoria:
producto, liderazgo e IA.

## Cómo leer la web

- **Qué hago:** diseño de agentes, despliegue y plataforma, observabilidad y coste, y producto y equipo.
- **Cómo trabajo:** el camino que recorre un cambio cuando trabajan personas y agentes. Pasa por especificación,
  agente con reglas, revisión humana, pruebas, evaluación con umbral y despliegue con vuelta atrás. Lo que falla en
  producción vuelve como prueba nueva.
- **Trayectoria:** mi historia por capítulos. Al bajar, el año cambia y se encienden las tres capas que fui sumando:
  **producto**, **liderazgo** e **IA**. El último capítulo es el siguiente: las tres a la vez.
- **Trabajo:** lo que he construido, sin capturas ni datos de clientes.
- **Preguntas con fuente:** las que suelen hacerme los reclutadores, con respuestas escritas a mano y **cada una con
  su fuente**.
- **Hablemos:** el correo se copia con un clic.

## Por qué las preguntas no las responde un chatbot

Podría haber puesto un asistente con IA que respondiera por mí. No lo he hecho, y es a propósito. En IA clínica aprendí
que una respuesta sin fuente no vale nada, por muy bien escrita que esté. Así que aquí aplico la regla que le pido a
cualquier sistema de IA que construyo: **si no hay fuente, no hay respuesta**.

## Qué vas a encontrar cada semana

Al menos una nota por semana, en español, sobre IA en producción, agentes de código y cómo se organiza un equipo para
trabajar con ellos sin perder el control. Algunos temas que tengo en la lista, sin fecha:

- Lo que aprendí liderando la plataforma de billetes de un país (pendiente).
- Cómo adoptaría agentes de código en un equipo en 90 días: ya publicada, como
  [Cómo metería agentes de código en un equipo en 90 días](/blog/agentes-de-codigo-en-90-dias/).
- Inyección de instrucciones por MCP: ataques y defensas (pendiente).
- El AI Act y los agentes: medir agentes, no personas (pendiente).
- Cuánto cuesta de verdad una tarea de un agente (pendiente).

## Las tres reglas con las que escribo

1. **Al menos una nota por semana.** Si hay más que contar, publico más.
2. **[Cifras con fuente](/blog/ficha-tecnica-de-un-ingeniero/).** Lo que se puede medir lleva de dónde sale. Lo que no,
   lo digo como opinión.
3. **Nada de datos de clientes ni de empresas.** Hablo de cómo trabajo y de lo que he aprendido, no de lo que no es mío.

## Cómo está hecha

Es una web estática hecha con Astro y Tailwind. Cada cambio empieza con una especificación en OpenSpec y sigue por una
rama y un pull request. Lo reviso en una vista previa y, cuando lo fusiono, se despliega solo en Cloudflare Pages. Es el
mismo camino que describo arriba, aplicado a mi propia web: lo cuento entero en [Cómo se hace](/como-se-hace/), y el
código está en [GitHub](https://github.com/aduenasdev/alejandroduenasreal.me).
