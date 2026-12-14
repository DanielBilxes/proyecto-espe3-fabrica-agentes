# Informe de implementación — Incremento 1

- Proyecto: Fábrica ARNES/SDD Python
- Versión: 2.0.0
- Fecha: 2026-12-14
- Runtime verificado: Python 3.13.13
- Resultado: Incremento 1 aceptado; Incremento 2 no iniciado

## Entregado

- arquitectura y límites de componentes;
- backlog, ADR-001, threat model, plan de pruebas y plan de incremento;
- paquete Python instalable y lockfile `uv.lock`;
- contratos Pydantic estrictos para WorkOrder, CycleState, AgentSpec, ToolSpec,
  SkillSpec y AgentResult;
- carga contextual de órdenes, confinamiento de rutas y hash canónico SHA-256;
- configuración local con red denegada;
- SQLite transaccional con migración base y recuperación de runs;
- logging JSONL mediante structlog;
- CLI Typer con `init`, `validate-work-order` y `--version`;
- 52 pruebas ejecutadas y aprobadas.

No se implementó ninguna parte de VALORANT.

## Evidencia de gates

| Comando | Exit code | Resultado |
|---|---:|---|
| `python -m ruff check .` | 0 | All checks passed |
| `python -m ruff format --check factory tests` | 0 | 33 archivos ya formateados |
| `python -m pyright` | 0 | 0 errores, 0 warnings, 0 informations |
| `python -m pytest` | 0 | 52 passed |
| `python -m pytest --cov=factory --cov-report=term-missing --cov-report=json` | 0 | 97.41 % |
| `python -m pip install --editable . --no-deps` | 0 | paquete 2.0.0 instalado |
| `factory --version` | 0 | `2.0.0` |
| `factory init` | 0 | SQLite y JSONL creados en `.factory/` |
| `factory validate-work-order examples/work_orders/bootstrap.json` | 0 | orden válida |

La cobertura real se conserva en `coverage.json`: 436 statements, 7 líneas no
cubiertas y 97.41 % total. El SHA-256 normalizado de la orden bootstrap es
`96ef5b5cf84e463dfa715a852a195802d547ec02c8b1b5d294595212d3bef65d`.

## Hashes de los artefactos previos al código

| Artefacto | SHA-256 |
|---|---|
| Arquitectura | `EF7C061BD893537628833071F5F060352CD37CB4768594447CD99DA1FC93BECA` |
| ADR-001 | `F75C7EA0912396447E60672949F0536985D32AE21FD71C7F055E20B429638FFD` |
| Backlog | `5718F74767459F00DDCAC6F5B812F7F8D90D66C15C425B73C1DAD96893A67C13` |
| Threat model | `1CE43DC1C04D806CD945703D090902136AEA834E8D9D837B712826FF5279F3A2` |
| Plan de pruebas | `C0D9AC5FE3F275B05EE6635FB91183D4EB08435732AC18485B12AC8378A9FABD` |
| Plan del incremento | `E0FADAD982E66FD2C095EDF9BCC3CA14770738760C66E12F1347532E3CD9947A` |

## Brechas y decisiones pendientes

1. El test de escape mediante symlink se omite en Windows porque crear el enlace
   requiere privilegio; traversal y destinos absolutos externos sí están probados.
2. SQLite/JSONL todavía no son evidencia criptográficamente append-only; corresponde
   a los incrementos de artefactos y observabilidad.
3. La CLI completa, registros, PolicyEngine, OrchestratorGraph, HarnessRunner,
   SandboxManager y agentes pertenecen a incrementos posteriores.
4. Docker está planificado para el Incremento 10.
5. El workspace de origen no era un repositorio Git. Posteriormente se inicializó
   un repositorio local en la rama `main`, se configuró el remoto de GitHub y se
   realizó un push exitoso al repositorio
   `DanielBilxes/proyecto-espe3-fabrica-agentes`. Los cambios posteriores de
   documentación están pendientes de un nuevo commit.

Estas brechas no contradicen el alcance del Incremento 1 y permanecen visibles; no
se declara avance sobre ellas.