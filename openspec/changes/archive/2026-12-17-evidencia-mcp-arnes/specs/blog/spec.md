## ADDED Requirements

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
