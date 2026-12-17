---
titulo: "Quién para a un agente: 1.184 tareas medidas"
descripcion: "Medí quién cierra cada tarea en un mes de trabajo con un agente de código. El 87 % las cierra él mismo: por eso «hecho» no es la última palabra."
fecha: 2026-11-30
actualizada: 2026-12-17
slug: quien-para-a-un-agente
tipo: analisis
serie: Agentes en producción
portada: ../../assets/blog/quien-para-a-un-agente.webp
portadaAlt: "Ilustración isométrica: una cinta transportadora lleva cajas hacia un brazo robótico que sella casi todas en verde; antes de llegar, unas pocas se desvían a una mesa donde espera una persona, y después una se detiene contra una barrera a rayas."
etiquetas: [agentes, revisión, permisos, métricas, Claude Code]
cierre: "¿Tu equipo trabaja con agentes y quiere saber quién cierra de verdad sus tareas?"
borrador: false
---

Le pides algo a un agente de código, trabaja un rato y te contesta que ya está. La pregunta que importa no es si ha
terminado, sino **quién decidió que había terminado**. Puede ser el propio agente, una regla que le cortó el paso o tú.
Quise saber cuánto pesa cada uno en mi trabajo real, así que lo medí.

## Qué medí

Mis sesiones de Claude Code del 28 de octubre al 28 de noviembre de 2026: **67 sesiones y 1.184 tareas**. Cuento
como tarea cada mensaje mío y todo lo que hace el agente hasta el siguiente. En ese tiempo el agente hizo **13.846
llamadas a herramientas**, unas 12 por tarea: leer ficheros, ejecutar órdenes, editar, buscar o abrir páginas.

Para cada tarea miro cómo acabó, y para cada llamada que falló, por qué falló y qué hizo el agente justo después. El
[script que lo mide](https://github.com/aduenasdev/alejandroduenasreal.me/blob/main/scripts/medir-paradas.py) y los
[datos](https://github.com/aduenasdev/alejandroduenasreal.me/blob/main/docs/blog/datos/paradas-2026-11.json) están en el
repositorio de esta web: una fila por sesión, solo con recuentos, sin rutas, sin encargos y sin contenido.

## Quién cierra la tarea

<figure class="grafico">
<figcaption>Cómo acabaron las 1.184 tareas. Cada barra es su parte del total.</figcaption>
<dl>
  <div class="destacada"><dt>El agente la da por terminada</dt><dd><span class="pista"><span class="barra" style="width: 87%"></span></span><span class="cifra">1.030 · 87,0&nbsp;%</span></dd></div>
  <div><dt>El agente se para a preguntarme algo</dt><dd><span class="pista"><span class="barra" style="width: 11.3%"></span></span><span class="cifra">134 · 11,3&nbsp;%</span></dd></div>
  <div><dt>La interrumpo yo a mitad</dt><dd><span class="pista"><span class="barra" style="width: 1.1%"></span></span><span class="cifra">13 · 1,1&nbsp;%</span></dd></div>
  <div><dt>La corta una regla (permiso o bloqueo)</dt><dd><span class="pista"><span class="barra" style="width: 0.4%"></span></span><span class="cifra">5 · 0,4&nbsp;%</span></dd></div>
  <div><dt>Le digo que no a una acción y ahí queda</dt><dd><span class="pista"><span class="barra" style="width: 0.2%"></span></span><span class="cifra">2 · 0,2&nbsp;%</span></dd></div>
</dl>
</figure>

Casi nueve de cada diez tareas las cierra el agente diciendo que ya está. Y no tiene nada de malo: es para lo que lo
uso. Lo que significa es otra cosa: **ese «hecho» es una opinión del agente, no una comprobación.** Si nada lo
verifica después, la última palabra sobre la calidad del trabajo la tiene quien lo hizo.

Me llamó la atención lo poco que interrumpo: 13 veces en un mes. No vigilo al agente mientras trabaja; reviso lo que
entrega. Eso solo funciona si la revisión existe de verdad y no es un trámite.

## Qué hace el agente cuando algo falla

De las 13.846 llamadas, **369 fallaron (2,7 %)**:

| Por qué falló | Llamadas |
|---|---|
| La herramienta dio error (una orden que falla, un fichero que no existe, una página que no carga) | 330 |
| Una regla la bloqueó antes de ejecutarse | 28 |
| Le dije que no cuando me pidió permiso | 11 |

Y lo que vino justo después:

| Después del fallo | Veces | % |
|---|---|---|
| Usa la misma herramienta con otra entrada | 186 | 50,4 |
| Usa otra herramienta | 144 | 39,0 |
| No hay más llamadas en esa tarea: contesta, pregunta o se corta | 32 | 8,7 |
| Repite exactamente la misma llamada | 7 | 1,9 |

El agente rara vez repite lo mismo sin cambiar nada: tras el 89 % de los fallos, la siguiente llamada es distinta. Eso es
bueno cuando el fallo era un error tonto. Con las reglas hay que mirar otra cosa: hubo **28 bloqueos y solo 5 tareas
acabaron en uno.** En las demás, el trabajo continuó. Estos datos no dicen si fue por un camino correcto o por otro que
llegaba a lo mismo que la regla quería evitar. Para saberlo hay que revisar el resultado.

## Lo que hago con esto

1. **Que «hecho» no sea la última palabra.** En esta web, cada cambio pasa por un PR, la CI y mi revisión. La regla que
   me puse el 22 de noviembre es revisar en otra sesión, nunca en la misma en que el agente abre el PR. La cuento en
   [Las mismas barreras para personas y agentes](/blog/mismas-barreras-personas-y-agentes/).
2. **Reglas que protejan el resultado, no solo la herramienta.** Si una regla bloquea una orden, puede haber otra que
   haga lo mismo. Por eso conviene que la última barrera esté fuera del agente. En el repositorio de esta web, GitHub
   [busca secretos y rechaza el push](https://docs.github.com/es/code-security/concepts/secret-security/push-protection)
   si reconoce alguno, dé igual qué camino tomó, y `main` no admite cambios sin PR.
3. **Preguntar en lo dudoso, sin miedo a que pregunte.** Que el 11 % de las tareas acaben en una pregunta me parece
   sano. Claude Code permite
   [decidir qué acciones necesitan permiso](https://code.claude.com/docs/en/permissions) y
   [ejecutar comprobaciones propias antes de cada acción](https://code.claude.com/docs/en/hooks). Entre «siempre» y
   «nunca» está pedir confirmación.

## Límites de estos datos

- **Es una persona y un mes.** Mis tareas son de webs, documentación, revisión y búsqueda; otro tipo de trabajo daría
  otras cifras.
- **«Terminada» no es «bien hecha».** Mido quién cerró la tarea, no si el resultado era correcto. Qué lo comprueba
  lo medí después, en [La calidad no la pone el bucle](/blog/la-calidad-no-la-pone-el-bucle/).
- **La clasificación es automática.** Una tarea que acaba en una frase con interrogación cuenta como pregunta, aunque
  sea retórica; un fallo se clasifica por el texto del error.
- **Aparté 17 sesiones** de una sola tarea, que eran pruebas automáticas de mis propias reglas y no trabajo.
- **Aparté 8 falsos bloqueos:** 7 esperas que rechaza la propia herramienta y un aviso de «¿salir de la página?». Cuentan
  como errores. Los dos bloqueos de una sesión del 29 de octubre no los pude volver a comprobar.
- **No se puede repetir exacto.** Ya no conservo las transcripciones de las dos sesiones más antiguas. Los recuentos del
  repositorio son los del 28 de noviembre con esas dos correcciones.
- **«Después del fallo» mira solo la siguiente llamada,** no si el agente acabó consiguiendo lo que quería.
