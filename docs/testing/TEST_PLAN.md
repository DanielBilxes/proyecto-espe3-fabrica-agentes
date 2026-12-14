# Plan de pruebas — Incremento 1

## Estrategia

Las pruebas se ejecutan de verdad y producen exit code y cobertura medible. Se usa
pytest para comportamiento, Ruff para lint/formato, Pyright en modo estricto para
tipado y pytest-cov para cobertura. El umbral global es 90 %.

## Matriz

| Área | Tipo | Casos principales |
|---|---|---|
| Schemas | unitario/negativo | válido, extra, ID vacío, enum, ruta absoluta, scope contradictorio, presupuesto negativo |
| Rutas | unitario/seguridad | ruta interna, `..`, absoluta, symlink externo |
| WorkOrderService | unitario | JSON válido, inválido, grande, input ausente, hash estable |
| Configuración | unitario | defaults, directorio confinado, extra rechazado |
| SQLite | unitario/integración | migración idempotente, FK, conflicto de hash, recuperación |
| Logging | unitario | JSONL parseable y campos obligatorios |
| CLI | integración | ayuda, init, validación válida e inválida |

## Comandos y gates

```powershell
python -m ruff check .
python -m ruff format --check .
python -m pyright
python -m pytest
python -m pytest --cov=factory --cov-report=term-missing --cov-report=json --cov-fail-under=90
```

Orden: Ruff check → Ruff format → Pyright → pytest → cobertura. Cualquier exit code
distinto de cero detiene el pipeline. No se corrige ni ignora un gate mediante
exclusiones ad hoc sin registrar una decisión.

## Evidencia

El cierre registra comando, exit code, resumen, cobertura y timestamp en
`implementation-report.md`. `coverage.json` es generado por la ejecución y no se
edita manualmente.

## Criterio de salida

Todos los gates en verde, ninguna prueba omitida por conveniencia, cobertura ≥ 90 %
y trazabilidad entre backlog, pruebas y archivos. Si falta un ejecutable, el gate
queda bloqueado, no aprobado.

