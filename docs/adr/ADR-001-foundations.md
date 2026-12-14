# ADR-001: Arquitectura fundacional local, estricta y por capas

- Estado: aceptado
- Fecha: 2026-06-20
- Alcance: Incremento 1

## Contexto

La fábrica necesita una base Python 3.13 auditable y recuperable. La especificación
exige Pydantic, Typer, structlog, SQLite, tipado estático y gates reales. También
prohíbe red, shell libre y efectos externos por defecto.

## Decisión

Adoptar un paquete Python por capas:

- Pydantic 2 para contratos estrictos y configuración;
- Typer como adaptador CLI;
- `sqlite3` de la biblioteca estándar detrás de `SQLiteStateStore`;
- structlog sobre `logging` para JSONL;
- SHA-256 sobre JSON canónico para identidad de entradas;
- rutas normalizadas y confinadas mediante una utilidad común;
- pytest, pytest-cov, Ruff y Pyright como gates obligatorios.

Se usa `sqlite3` directamente en el Incremento 1 para reducir superficie y mantener
explícitas las transacciones. La adopción de SQLAlchemy/SQLModel se reevaluará si
las relaciones de los incrementos posteriores justifican el coste de migración.

## Consecuencias

Positivas:

- arranque local pequeño y determinista;
- reglas de seguridad comprobables de forma aislada;
- contratos reutilizables por el arnés futuro;
- persistencia sin servicio externo.

Costes:

- las consultas y migraciones se escriben explícitamente;
- SQLite limita concurrencia distribuida;
- aún no existe aislamiento fuerte contra un proceso host comprometido.

## Alternativas descartadas

- PostgreSQL: dependencia operativa innecesaria para el MVP local.
- ORM desde el inicio: añade abstracción antes de estabilizar el modelo interno.
- configuración permisiva mediante diccionarios: contradice schemas estrictos.
- comandos `run` simulados: producirían una falsa impresión de orquestación.

## Criterio de revisión

Revisar al diseñar persistencia completa o ejecución concurrente. Un cambio deberá
preservar IDs, hashes y migraciones existentes.

