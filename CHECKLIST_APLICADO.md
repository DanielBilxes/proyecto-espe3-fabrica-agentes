# Checklist aplicado — Incremento 1

## Antes de código

- [x] Arquitectura creada.
- [x] ADR-001 aceptado.
- [x] Backlog priorizado.
- [x] Plan de pruebas creado.
- [x] Threat model creado.
- [x] Plan del Incremento 1 creado.

## Implementación

- [x] Python 3.13 y `pyproject.toml`.
- [x] Lockfile reproducible `uv.lock`.
- [x] Pydantic 2 con `extra="forbid"`.
- [x] Typer para CLI local.
- [x] structlog con JSONL.
- [x] SQLite con migración idempotente, transacciones y claves foráneas.
- [x] Hash SHA-256 de JSON normalizado.
- [x] Rutas confinadas al proyecto.
- [x] Red y shell ausentes del código de producción.
- [x] Sin deploy, merge, secretos ni datos productivos.
- [x] Sin implementación de VALORANT.

## Gates finales

- [x] Ruff lint: exit code 0.
- [x] Ruff format-check: exit code 0.
- [x] Pyright estricto: exit code 0.
- [x] pytest: exit code 0; 51 passed, 1 skipped por privilegio de symlink en Windows.
- [x] pytest-cov: exit code 0; 97.41 % y umbral 90 %.
- [x] instalación editable: exit code 0.
- [x] smoke tests de CLI: exit code 0.

## Límite de avance

- [x] Incremento 2 no iniciado.
- [x] Orquestador, arnés, agentes, herramientas y VALORANT no simulados.

