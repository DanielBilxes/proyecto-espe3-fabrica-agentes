# Arquitectura de la Fábrica ARNES/SDD — Incremento 1

## Propósito y alcance

Este documento define la arquitectura fundacional de la Fábrica ARNES/SDD 2.0.0.
El Incremento 1 entrega contratos estrictos, CLI local, configuración, persistencia
SQLite, logging estructurado y pruebas. No implementa agentes, herramientas,
políticas, arnés, orquestación ni la aplicación VALORANT.

## Principios arquitectónicos

1. Denegación por defecto y ausencia de red.
2. Modelos Pydantic estrictos con propiedades adicionales rechazadas.
3. Rutas de usuario relativas y confinadas al proyecto.
4. Estado durable en SQLite y eventos estructurados en JSONL.
5. Separación entre contrato, servicio, persistencia y presentación CLI.
6. Ninguna operación declara éxito sin resultado verificable.
7. Los componentes futuros dependerán de interfaces fundacionales, no de la CLI.

## Contexto

```text
Usuario local
    |
    v
CLI Typer
    |
    +--> Configuración Pydantic
    +--> WorkOrderService --> contratos Pydantic
    +--> StateStore -------> SQLite
    `--> Logging ----------> JSONL
```

La CLI es un adaptador de entrada. No contiene reglas de dominio. El servicio de
órdenes valida contenido y referencias locales. El almacén encapsula SQLite. El
logging registra eventos, pero nunca sustituye el estado durable.

## Estructura objetivo del repositorio

```text
factory-arnes-sdd/
├── factory/
│   ├── cli/
│   ├── common/
│   ├── config/
│   ├── logging/
│   ├── schemas/
│   ├── services/
│   └── state/
├── docs/
│   ├── adr/
│   ├── architecture/
│   ├── requirements/
│   ├── security/
│   └── testing/
├── examples/work_orders/
├── tests/
│   ├── integration/
│   └── unit/
├── pyproject.toml
└── README.md
```

Los directorios reservados para incrementos 2–10 se crearán cuando contengan una
implementación real. No se crean módulos vacíos para simular avance.

## Componentes del Incremento 1

| Componente | Responsabilidad | No puede |
|---|---|---|
| `factory.schemas` | Contratos y validación estructural | Acceder a filesystem o DB |
| `WorkOrderService` | Carga, validación contextual y hash | Crear o ejecutar runs |
| `FactorySettings` | Resolver configuración local segura | Leer secretos o red |
| `SQLiteStateStore` | Migrar y persistir proyectos/runs | Orquestar fases |
| `factory.logging` | Emitir JSONL estructurado | Alterar estado de dominio |
| `factory.cli` | Traducir comandos a servicios | Ejecutar shell o herramientas |

## Flujo de validación de una orden

1. La CLI recibe una ruta.
2. Se comprueba que la ruta esté dentro del proyecto.
3. Se carga JSON con límite de tamaño.
4. Pydantic rechaza tipos, enums o propiedades no declaradas.
5. El servicio detecta contradicciones y valida inputs locales/remotos.
6. Se serializa de forma canónica y se calcula SHA-256.
7. La CLI devuelve un resultado explícito y registra un evento JSONL.

## Modelo de persistencia inicial

La migración 1 crea `schema_migrations`, `projects`, `work_orders` y `runs`.
Las claves foráneas están activas. Una orden persistida es inmutable por ID y hash;
un conflicto se rechaza. Cada run pertenece a un proyecto y referencia una orden.
El estado posterior se ampliará sin romper estos identificadores.

## Límites de confianza

- El archivo de orden y sus inputs son datos no confiables hasta validación.
- El directorio del proyecto es el único límite de lectura autorizado.
- `.factory/` es el único límite de escritura del Incremento 1.
- SQLite y JSONL son evidencia local; su endurecimiento append-only llega en los
  incrementos de artefactos y observabilidad.
- No existe adaptador de red ni ejecución de procesos en este incremento.

## Compatibilidad futura

`WorkOrder`, `CycleState`, `AgentSpec`, `ToolSpec`, `SkillSpec` y `AgentResult`
constituyen contratos versionados. OrchestratorGraph y HarnessRunner se añadirán en
el Incremento 3 y consumirán estos modelos sin pasar por la CLI.

