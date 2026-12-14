# Trazabilidad del Incremento 1

| Backlog | Implementación | Verificación |
|---|---|---|
| I1-001 | `pyproject.toml`, `uv.lock`, paquete `factory` | instalación editable, Ruff, Pyright |
| I1-002 | `factory/schemas/work_order.py` | `test_work_order_schema.py` |
| I1-003 | `factory/schemas/agent.py`, `cycle.py` | `test_contract_schemas.py` |
| I1-004 | `factory/services/work_orders.py` | `test_work_order_service.py`, CLI integración |
| I1-005 | `factory/config/settings.py` | `test_settings.py` |
| I1-006 | `factory/state/sqlite.py` | `test_state_store.py` |
| I1-007 | `factory/logging/setup.py` | `test_logging.py`, smoke test `factory init` |
| I1-008 | `factory/cli/app.py` | `test_cli.py`, entrypoint instalado |
| I1-009 | `tests/unit` | pytest y pytest-cov |
| I1-010 | `tests/integration/test_cli.py` | 4 pruebas de integración |
| I1-011 | configuración en `pyproject.toml` | todos los comandos con exit code 0 |
| I1-012 | `README.md`, `docs`, informes | revisión de archivos y hashes SHA-256 |

## Criterios de la especificación cubiertos ahora

- FAC-AC-001: orden inválida rechazada antes de implementación.
- FAC-AC-007: entradas y resultados de prueba con contenido real.
- FAC-AC-009: comandos y exit codes registrados.
- FAC-AC-010: cobertura generada por pytest-cov.
- FAC-AC-014: estado base recuperable desde SQLite.
- FAC-AC-019: lint, tipado y pruebas ejecutados.

Los criterios dependientes de arnés, herramientas, sandbox de procesos, aprobaciones,
agentes, artefactos por run o Docker permanecen fuera del Incremento 1.

