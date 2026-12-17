## Por qué

La auditoría del 16-12-2026 y su comprobación encontraron erratas y contradicciones que restan credibilidad a una web
que presume de decir solo hechos comprobables:

- en el crédito obligatorio del diseño falta un espacio: «con licenciaCC BY 4.0»;
- «Cómo se hace» dice que reviso los PR «en cuanto el agente los abre», cuando la misma página y `AGENTS.md` dicen que
  fusiono en otra sesión, nunca en la que se abrió el PR (regla desde el 22-11-2026);
- la ficha técnica dice 16 PR fusionados y 0,7 h de mediana, y «Las mismas barreras» dice 20 PR el mismo 22 de
  noviembre. Las dos cifras son ciertas a horas distintas (16 a las 20:24 UTC, 20 a las 20:41, tras fusionar del #19
  al #22), pero juntas parecen un error;
- en escritorio, los capítulos que no están en el centro de la trayectoria bajan a opacidad 0,45 (el próximo, a 0,6),
  y su texto queda por debajo de WCAG AA;
- el menú compacto (móvil y tableta) no marca la página actual con `aria-current`;
- la mediana hasta fusionar se lee mal en décimas de hora («0,3 h»).

## Qué cambia

- `src/pages/como-se-hace.astro`: espacio antes de la licencia en el crédito; la frase sobre la revisión dice que
  fusiono en otra sesión tras mirar la vista previa y el diff; la mediana hasta fusionar se enseña en minutos
  aproximados («≈ 18 min») si baja de una hora, porque `metricas.py` la redondea a décimas de hora.
- `src/styles/global.css`: los capítulos atenuados pasan a opacidad 0,8 (los normales y el próximo), con lo que su texto
  cumple AA en los dos temas.
- `src/layouts/Base.astro`: el menú compacto lleva `aria-current="page"` igual que el de escritorio.
- `src/content/blog/2026-11-23-ficha-tecnica-de-un-ingeniero.md`: la fila de PR y la de la mediana usan la misma foto
  que «Las mismas barreras»: 20 PR fusionados en 90 días a 22-11-2026 y 0,1 h (unos 6 minutos) de mediana.

## Qué queda fuera

- Cambiar `scripts/metricas.py`, que es copia del kit `agentes-con-control`: la conversión a minutos se hace al pintar.
- Las demás imprecisiones de las notas (van en `precision-de-las-notas`) y el resto de la auditoría.
