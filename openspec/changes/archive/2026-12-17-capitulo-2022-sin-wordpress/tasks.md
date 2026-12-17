## 1. Texto

- [x] 1.1 Capítulo de 2022 sin el SaaS sobre WordPress y con México y Panamá (se comprueba contra `cv-es.html`: Global Enterprise & Solutions y TravelAsist)
- [x] 1.2 Ninguna otra mención de WordPress ni de la constructora en `src/`, `scripts/` ni las specs (se comprueba con `git grep -i "wordpress\|constructora"`)
- [x] 1.3 Terraform solo en el proyecto de Panamá y Kafka o RabbitMQ solo en Viajando, como pide la spec `identidad`

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde; enlaces internos de `dist/` sin rotos
- [x] 2.2 Capturas de `/` a 390, 768 y 1440 px, en noche y en día, sin desbordamiento ni errores de consola
- [x] 2.3 El cambio se archiva en el último commit de este PR antes de abrirlo
