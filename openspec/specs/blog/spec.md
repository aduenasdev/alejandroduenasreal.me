# blog Specification

## Purpose

Un blog en español e indexable, con al menos una nota por semana y sin tope, pensado para reclutadores y responsables técnicos.

## Requirements

### Requirement: Todo en español
El blog SHALL publicarse solo en español: `lang="es"`, textos de la interfaz en español y ninguna ruta en otro idioma.

#### Scenario: Una nota publicada
- **WHEN** se abre `/blog/<slug>/`
- **THEN** la página lleva `lang="es"`, `inLanguage: "es"` en su JSON-LD y no existe ninguna ruta `/en/`

### Requirement: Borradores
`borrador: true` MUST dejar la nota fuera de las páginas, el RSS y el sitemap. Los ficheros que empiezan por `_` no
se publican.

#### Scenario: Una nota en borrador
- **WHEN** una nota tiene `borrador: true`
- **THEN** no existe su página en `dist/`, ni aparece en el índice, el RSS o el sitemap

### Requirement: Sin notas, sin indexar
Si no hay notas publicadas, el índice del blog SHALL llevar `noindex`, MUST NOT aparecer en el sitemap y el menú
MUST NOT enlazarlo.

#### Scenario: Blog vacío
- **WHEN** no hay notas publicadas
- **THEN** `/blog/` lleva `noindex`, el menú no tiene «Notas» y la portada no tiene la sección Notas

### Requirement: Indexable
Con notas publicadas, el índice y cada nota SHALL ser indexables: sin `noindex`, con `canonical` propio y presentes en
`sitemap.xml`.

#### Scenario: Primera nota publicada
- **WHEN** se publica la primera nota
- **THEN** `/blog/` y `/blog/<slug>/` aparecen en el sitemap y no llevan `noindex`

### Requirement: RSS
SHALL existir `/blog/rss.xml` en RSS 2.0 con las notas publicadas.

#### Scenario: Leer el RSS
- **WHEN** se pide `/blog/rss.xml`
- **THEN** es XML válido con `<language>es</language>` y un `<item>` por nota publicada

### Requirement: Tarjetas
Cada nota SHALL mostrarse en una tarjeta con la portada (o la trama del color de su tipo), el tipo, la serie si la
hay, la fecha corta con año, los minutos de lectura, el título y la descripción.

#### Scenario: Nota sin portada
- **WHEN** una nota no tiene `portada`
- **THEN** su tarjeta muestra un círculo en trama del color de su tipo

#### Scenario: Fecha con año
- **WHEN** se abre `/blog/`
- **THEN** la tarjeta de la nota del 23-11-2026 dice «23 nov 2026»

### Requirement: JSON-LD
Cada nota SHALL llevar `BlogPosting` con título, descripción, fecha de publicación, fecha de modificación, idioma, autor, imagen y URL.

#### Scenario: Validar el JSON-LD de una nota
- **WHEN** se lee el JSON-LD de una nota
- **THEN** es de tipo `BlogPosting` con `headline`, `description`, `datePublished`, `dateModified`, `inLanguage`, `author`, `image` y `url`

### Requirement: Slugs únicos
El build MUST fallar si dos notas publicadas comparten `slug`. Varias notas MAY publicarse en la misma semana ISO.

#### Scenario: Slug repetido
- **WHEN** dos notas publicadas tienen el mismo `slug`
- **THEN** `npm run build` falla diciendo qué slug está repetido

#### Scenario: Dos notas la misma semana
- **WHEN** hay dos notas publicadas con fechas 2026-12-07 y 2026-12-09 y slugs distintos
- **THEN** `npm run build` termina bien y publica las dos

### Requirement: Ruta /notas
El sitio SHALL redirigir con 301 `/notas` y `/notas/` a `/blog/`, y no SHALL redirigir ninguna otra ruta bajo `/notas/`.

#### Scenario: Alguien escribe /notas
- **WHEN** se pide `https://alejandroduenasreal.me/notas` o `https://alejandroduenasreal.me/notas/`
- **THEN** la respuesta es un 301 con `Location: /blog/`, y `/blog/` responde 200

#### Scenario: Una nota que no existe bajo /notas
- **WHEN** se pide `https://alejandroduenasreal.me/notas/cualquier-cosa`
- **THEN** la respuesta es la página 404

### Requirement: Firma y fechas
Cada nota SHALL mostrar bajo el título la firma con el nombre del autor enlazado a la portada, la fecha de publicación
y, si la nota tiene `actualizada`, la fecha de actualización. El build MUST fallar si `actualizada` es anterior a
`fecha`.

#### Scenario: Nota corregida
- **WHEN** una nota tiene `fecha: 2026-11-23` y `actualizada: 2026-12-17`
- **THEN** la página dice «Por Alejandro Dueñas Real · Publicado el 23 de noviembre de 2026 · Actualizado el 17 de diciembre de 2026» y el JSON-LD lleva `dateModified` del 17-12

#### Scenario: Fecha de actualización imposible
- **WHEN** una nota tiene `actualizada` anterior a `fecha`
- **THEN** `npm run build` falla diciendo qué nota es

### Requirement: Imagen para compartir de cada nota
Una nota con `portada` MUST llevar `portadaAlt` no vacío (si falta, el build MUST fallar) y SHALL usar como imagen para
compartir su portada recortada a 1200×630, en `og:image`, `twitter:image` y el JSON-LD. Una nota sin portada SHALL usar
`og.png`.

#### Scenario: Nota con portada
- **WHEN** se lee el `<head>` de una nota con portada
- **THEN** `og:image` apunta a un JPEG de 1200×630 sacado de su portada, con `og:image:alt` igual a `portadaAlt`

#### Scenario: Nota con portada sin texto alternativo
- **WHEN** una nota tiene `portada` y no tiene `portadaAlt` (o está en blanco)
- **THEN** `npm run build` falla indicando que falta `portadaAlt`

### Requirement: Una sola llamada al final
Cada nota SHALL terminar con una sola llamada a `/#hablemos`: la caja final con la frase de `cierre` o, sin ella, «¿Te
ha servido?». El cuerpo de la nota MUST NOT llevar su propio enlace final a `/#hablemos`.

#### Scenario: Nota con cierre
- **WHEN** se abre una nota con `cierre`
- **THEN** la caja final enseña esa frase y el botón «Hablemos →», y no hay otro enlace a `/#hablemos` justo antes

### Requirement: Etiquetas, relacionadas y RSS a la vista
Cada nota SHALL mostrar sus etiquetas y hasta tres notas relacionadas (primero de la misma serie, luego por etiquetas
en común), sin repetir la anterior ni la siguiente. El índice SHALL enlazar el RSS con un texto visible.

#### Scenario: Nota de una serie
- **WHEN** se abre una nota de la serie «Agentes en producción» con otras notas en la serie
- **THEN** aparece «Relacionadas» con notas de esa serie que no son la anterior ni la siguiente

#### Scenario: Índice
- **WHEN** se abre `/blog/`
- **THEN** hay un enlace visible «Suscríbete por RSS» a `/blog/rss.xml`

### Requirement: Contacto al final del índice
Con notas publicadas, el índice del blog SHALL terminar con una sola caja que enlace a `/#hablemos`, después de las
tarjetas. MUST NOT prometer un plazo de respuesta.

#### Scenario: Final del índice
- **WHEN** se llega al final de `/blog/`
- **THEN** tras la última tarjeta hay una caja con el botón «Hablemos →», que lleva a `/#hablemos`

### Requirement: Tipo distinguible sin color
La marca del tipo de cada nota, en la tarjeta y en la nota, SHALL tener una forma propia además de su color: guía,
cuadrado; opinión, círculo; análisis, rombo; caso, triángulo.

#### Scenario: Guía y opinión de noche
- **WHEN** se abre `/blog/` en noche, donde guía y opinión comparten verde
- **THEN** la marca de una guía es un cuadrado y la de una opinión, un círculo

### Requirement: Tablas de las notas legibles
Las tablas del cuerpo de las notas SHALL tener una cabecera con fondo propio y en negrita, y filas alternas
sombreadas, en los dos temas. Una tabla que no quepa en la columna SHALL desplazarse dentro de su caja, que MUST poder
recibir el foco del teclado y llevar un nombre accesible.

#### Scenario: Tabla de día
- **WHEN** se abre en día una nota con tabla
- **THEN** la cabecera tiene un fondo distinto del de la página y las filas pares van sombreadas

#### Scenario: Con teclado
- **WHEN** se llega con Tab a una tabla más ancha que la pantalla y se pulsa la flecha derecha
- **THEN** la tabla se desplaza y la página no

### Requirement: Título de la tarjeta al pasar
Al pasar el puntero por una tarjeta de nota, su título SHALL subrayarse en verde.

#### Scenario: Pasar por una tarjeta
- **WHEN** el puntero está sobre una tarjeta de `/blog/`
- **THEN** su título aparece subrayado

### Requirement: Gráficos de las notas
Un gráfico de una nota SHALL ser HTML y CSS dentro de la nota, con una fila por medida: su nombre, su barra y su cifra
escrita. MUST leerse sin JavaScript y en los dos temas, y SHALL usar el gris de contexto para todas las filas salvo la
que importa, en verde. Sus cifras MUST coincidir con los datos enlazados de la nota. Sus barras MUST estar quietas: cada
una empieza donde empieza su nombre y mide su porcentaje de la pista, sin heredar animaciones de otras partes de la web.

#### Scenario: Quién para a un agente
- **WHEN** se abre `/blog/quien-para-a-un-agente/`
- **THEN** el gráfico tiene cinco filas cuyas cifras suman 1.184, y solo «El agente la da por terminada» va en verde

#### Scenario: Sin JavaScript
- **WHEN** se abre `/blog/un-arreglo-dice-que-arregla/` con JavaScript desactivado
- **THEN** se ven las cuatro filas del gráfico con sus cifras: 92, 69, 20 y 16

#### Scenario: Barras quietas
- **WHEN** se mide la posición de las barras de un gráfico y se vuelve a medir 20 segundos después
- **THEN** no se han movido, y cada barra empieza en el mismo borde que el nombre de su fila

### Requirement: Código de las notas, probado
Si una nota enseña código que el repositorio prueba, ese código MUST ser carácter a carácter el del fichero probado, y la
CI SHALL ejecutar sus pruebas en cada PR. Las cifras de un experimento que cuente la nota MUST salir de los datos
enlazados, que SHALL apuntar el modelo y la versión de la herramienta con que se obtuvieron.

#### Scenario: El hook de «MCP dentro del arnés»
- **WHEN** la CI ejecuta `python3 scripts/mcp-arnes/probar_hooks.py`
- **THEN** todos los casos dan lo esperado, el código de la nota es el de `scripts/mcp-arnes/mcp_guarda.py` y sale con 0

#### Scenario: El código de la nota cambia sin su fichero
- **WHEN** se cambia el bloque de Python de la nota y no `scripts/mcp-arnes/mcp_guarda.py`
- **THEN** `probar_hooks.py` sale con 1 y el PR no pasa la CI

### Requirement: Bloques de texto que caben
Un bloque marcado como `text` en una nota (una ficha, un mensaje) SHALL partir sus líneas al ancho de la columna, sin
desplazamiento horizontal, en móvil y en escritorio. Los bloques de código de un lenguaje MAY seguir desplazándose.

#### Scenario: La ficha de nivel 1 del semáforo
- **WHEN** se abre `/blog/semaforo-de-especificacion/` a 390 px y a 1440 px
- **THEN** el bloque de la ficha no tiene desplazamiento horizontal y se leen sus cuatro reglas CUANDO y ENTONCES enteras

### Requirement: Aviso de contenido a los lados
Una tabla o un bloque de código de una nota que no quepa en la columna SHALL mostrar una sombra en el borde por donde
queda contenido, sin JavaScript y en los dos temas. Al llegar al final, la sombra de ese borde MUST desaparecer.

#### Scenario: Código sin desplazar
- **WHEN** se abre `/blog/mcp-dentro-del-arnes/` a 390 px
- **THEN** los bloques de código que no caben llevan sombra en el borde derecho y no en el izquierdo

#### Scenario: Tabla que cabe
- **WHEN** se abre a 1440 px una nota con una tabla que cabe
- **THEN** la tabla no lleva sombra en ningún borde
