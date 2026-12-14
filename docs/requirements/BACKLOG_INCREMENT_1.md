# Backlog del Incremento 1

## Objetivo

Construir la base ejecutable de la fábrica sin implementar el ciclo SDD ni la
aplicación VALORANT.

| ID | Prioridad | Entrega | Criterios de aceptación |
|---|---:|---|---|
| I1-001 | P0 | Estructura y `pyproject.toml` | Instalable en Python 3.13; dependencias y gates declarados |
| I1-002 | P0 | Contrato `WorkOrder` | Rechaza extras, IDs vacíos, rutas absolutas, presupuestos negativos y scope contradictorio |
| I1-003 | P0 | Contratos base restantes | `CycleState`, specs y resultados validan estados/enums y extras |
| I1-004 | P0 | Servicio de órdenes | Carga JSON, confina rutas, comprueba inputs y calcula hash canónico |
| I1-005 | P0 | Configuración | Defaults seguros; escritura limitada a `.factory`; extras rechazados |
| I1-006 | P0 | Persistencia SQLite | Migración idempotente; FK activas; proyecto, orden y run recuperables |
| I1-007 | P0 | Logging JSONL | Eventos parseables, con timestamp, nivel y nombre de evento |
| I1-008 | P0 | CLI | `init` y `validate-work-order` funcionales; errores con exit code no cero |
| I1-009 | P0 | Pruebas unitarias | Cubren schemas, rutas, hash, configuración, DB y logging |
| I1-010 | P0 | Prueba de integración CLI | Inicializa workspace y valida una orden real |
| I1-011 | P0 | Gates | Ruff, Pyright, pytest y cobertura pasan; cobertura ≥ 90 % |
| I1-012 | P1 | Documentación y evidencia | README, arquitectura, ADR, amenazas, pruebas, trazabilidad e informe |

## Exclusiones explícitas

- registros de agentes, herramientas y skills;
- PolicyEngine, ApprovalGate, SandboxManager y BudgetManager;
- OrchestratorGraph y HarnessRunner;
- ejecución de agentes o herramientas;
- acceso de red, deploy, merge o secretos;
- cualquier activo funcional de VALORANT.

## Orden de ejecución

`I1-001 → I1-002/003/005 → I1-004/006/007 → I1-008 → I1-009/010 → I1-011 → I1-012`.
Un fallo en I1-011 bloquea el cierre y cualquier inicio del Incremento 2.

