# Plan de ejecución — Incremento 1

## Secuencia

1. Crear metadatos de paquete, configuración de Ruff/Pyright/pytest y árbol mínimo.
2. Implementar tipos comunes y contratos Pydantic estrictos.
3. Implementar confinamiento de rutas, JSON canónico y hashing.
4. Implementar configuración segura y servicio de órdenes.
5. Implementar migración y almacén SQLite transaccional.
6. Implementar logging JSONL y comandos `init`/`validate-work-order`.
7. Añadir ejemplo de bootstrap y documentación de uso.
8. Crear pruebas unitarias, negativas y de integración.
9. Ejecutar gates en orden y corregir sin ampliar alcance.
10. Generar trazabilidad e informe con resultados reales.

## Hitos de detención

- No se escribe implementación antes de aceptar arquitectura, ADR, backlog, plan de
  pruebas y threat model en el repositorio.
- No se declara cerrado el incremento con un gate fallido o no ejecutado.
- No se inicia el Incremento 2 en este trabajo, incluso si todos los gates pasan.

## Resultado verificable

Un usuario puede inicializar el almacenamiento local y validar una orden de trabajo
desde la CLI. La validación devuelve un SHA-256 reproducible; los errores generan
exit code no cero; SQLite conserva entidades base y el log contiene JSON por línea.

