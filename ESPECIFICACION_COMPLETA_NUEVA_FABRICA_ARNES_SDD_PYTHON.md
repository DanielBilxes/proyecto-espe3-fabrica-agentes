# Especificación completa de la nueva Fábrica ARNES/SDD en Python

## 1. Identificación

| Campo | Valor |
|---|---|
| Nombre | Fábrica ARNES/SDD Python |
| Versión inicial | 2.0.0 |
| Tipo | Orquestador local y auditable de agentes para proyectos de software |
| Lenguaje principal | Python 3.13 |
| Paradigma | Spec-Driven Development |
| Ejecución predeterminada | Local, `dry-run`, sandbox obligatorio |
| Enfoque | Desarrollo web, APIs, datos, pruebas, seguridad y documentación |
| Estado esperado del primer MVP | Operativo en entorno local, no autónomo en producción |
| Aplicación objetivo inicial | Plataforma profesional y competitiva para VALORANT |
| Restricción cuantitativa del producto | 10 casos de uso, 30 flujos, 40 tablas, 40 endpoints, 30 pantallas, 60 reglas y 100 `CHECK` |

---

# 2. Propósito

La fábrica debe recibir una orden de trabajo, convertirla en una especificación verificable y conducirla a través de un ciclo SDD controlado.

Toda ejecución de agentes debe pasar por un arnés común que aplique:

- permisos;
- políticas;
- contexto;
- memoria;
- presupuesto;
- validaciones;
- seguridad;
- observabilidad;
- trazabilidad;
- aprobación humana;
- aislamiento mediante sandbox.

La fábrica debe ser capaz de producir y mantener aplicaciones web de forma reproducible, auditable y segura, sin ejecutar efectos externos sensibles sin aprobación humana explícita.

La fábrica no debe depender de respuestas estáticas. Cada salida debe derivarse de:

- la orden de trabajo;
- el contexto del proyecto;
- los artefactos existentes;
- las reglas del ciclo;
- las herramientas realmente ejecutadas;
- la evidencia obtenida.

---

# 3. Objetivos

## 3.1 Objetivo general

Construir una fábrica multiagente en Python capaz de planificar, implementar, probar, documentar y auditar proyectos de software utilizando un ciclo SDD.

## 3.2 Objetivos específicos

1. Validar órdenes de trabajo mediante schemas estrictos.
2. Ejecutar agentes exclusivamente mediante un arnés central.
3. Controlar herramientas mediante allowlists.
4. Impedir escrituras fuera del sandbox.
5. Registrar evidencia, hashes, comandos, resultados y costos.
6. Mantener memoria global, de proyecto y de agente separadas.
7. Detener automáticamente el ciclo ante gates fallidos.
8. Requerir aprobación humana para efectos sensibles.
9. Ejecutar pruebas, análisis de seguridad y cobertura reales.
10. Generar artefactos reproducibles y verificables.
11. Mantener una matriz de trazabilidad completa.
12. Permitir reanudar un run interrumpido.
13. Soportar múltiples proyectos.
14. Mantener el estado recuperable después de errores.
15. Preparar la implementación de la aplicación VALORANT sin construirla antes de que la fábrica sea aceptada.

---

# 4. Alcance

## 4.1 Incluido

- CLI local.
- Recepción de órdenes de trabajo.
- Validación de schemas.
- Orquestación de fases.
- Registro de agentes.
- Registro de herramientas.
- Registro de skills.
- Motor de políticas.
- Gates de aprobación.
- Gestión de contexto.
- Gestión de memoria.
- Validadores independientes.
- Ejecución controlada de herramientas.
- Sandboxing.
- Logging estructurado.
- Métricas y consumo.
- Gestión de presupuesto.
- Generación de artefactos.
- Análisis de requisitos.
- Planificación.
- Desglose de tareas.
- Implementación controlada.
- Pruebas.
- Cobertura.
- Análisis de seguridad.
- Documentación.
- Handoff final.
- Recuperación de runs.
- Trazabilidad.
- Auditoría.

## 4.2 Excluido del primer MVP

- Deploy autónomo.
- Merge automático.
- Uso de secretos productivos.
- Escritura en bases de datos productivas.
- Modificación de infraestructura real.
- Ejecución arbitraria de shell.
- Acceso de red libre.
- Ejecución distribuida entre múltiples servidores.
- Kubernetes obligatorio.
- Autoscaling automático.
- Facturación real con proveedores externos.
- Toma de decisiones irreversibles sin aprobación.
- Operación autónoma en producción.

## 4.3 Permitido solo con aprobación humana

- Deploy.
- Merge.
- Escritura externa.
- Acceso a secretos.
- Escritura en base de datos no efímera.
- Acceso a datos productivos.
- Cambios de infraestructura.
- Llamadas externas con efectos.
- Incrementos de costo.
- Eliminación irreversible.
- Publicación de paquetes.
- Envío de correos reales.
- Modificación de repositorios remotos.

---

# 5. Principios obligatorios

1. Ningún agente se ejecuta fuera de `HarnessRunner.run_agent(agent_id, state)`.
2. El orquestador no ejecuta herramientas directamente.
3. Toda orden de trabajo se valida con schema estricto.
4. Las propiedades adicionales no definidas deben rechazarse.
5. Toda herramienta se deniega por defecto.
6. Cada agente solo usa herramientas de su allowlist.
7. Toda escritura debe permanecer dentro del proyecto y run autorizados.
8. El shell libre está prohibido.
9. La red está denegada por defecto.
10. Los efectos sensibles requieren aprobación humana.
11. Un gate fallido detiene el ciclo.
12. `needs_user_input` detiene el run.
13. Las pruebas deben ejecutarse realmente.
14. La cobertura no puede ser inventada.
15. Los costos solo reflejan ejecuciones reales.
16. Las afirmaciones críticas deben apuntar a evidencia.
17. La evidencia histórica no debe sobrescribirse.
18. Los artefactos vacíos o inconsistentes deben rechazarse.
19. La memoria debe incluir origen, TTL, confianza y rollback.
20. Toda decisión relevante de arquitectura debe registrarse como ADR.
21. La fábrica debe ser reproducible.
22. La fábrica debe ser recuperable.
23. La fábrica debe ser auditable.
24. La fábrica debe ser segura por defecto.
25. La fábrica debe mantener separación entre proyecto, run y agente.
26. Ningún agente puede declarar éxito sobre su propia salida sin validación independiente.
27. La documentación por sí sola no demuestra implementación.
28. La aplicación objetivo no puede considerarse terminada solo por cumplir cantidades en papel.
29. La fábrica debe mantener el producto ejecutable durante el desarrollo.
30. El MVP de la aplicación debe respetar los mínimos 10/30/40/40/30/60/100.

---

# 6. Stack tecnológico de la fábrica

## 6.1 Lenguaje y runtime

- Python 3.13.
- Tipado estático obligatorio.
- `pyproject.toml`.
- `uv` como gestor de dependencias recomendado.

## 6.2 Frameworks y librerías principales

- Pydantic 2 para schemas y modelos.
- Typer para CLI.
- structlog para logging estructurado.
- pytest para pruebas.
- pytest-cov para cobertura.
- Ruff para lint y formato.
- Pyright o mypy para tipado.
- Jinja2 para plantillas de artefactos.
- SQLModel o SQLAlchemy para persistencia local.
- Alembic para migraciones internas.
- httpx para adaptadores HTTP controlados.
- tenacity para reintentos.
- jsonschema para validación adicional.
- networkx para grafos de dependencias.
- rich para salida de consola.
- cryptography para firmas y hashes cuando corresponda.
- portalocker o equivalente para bloqueo de archivos.
- watchdog opcional para observar cambios locales.

## 6.3 Persistencia de la fábrica

### MVP local

- SQLite.
- Artefactos en filesystem.
- Logs JSONL.
- Evidencia inmutable por run.

### Escalamiento futuro

- PostgreSQL.
- Redis.
- Object storage.
- Cola distribuida.
- Ejecución concurrente controlada.

## 6.4 Aplicación objetivo

La primera aplicación generada utilizará:

- Python 3.13.
- Django 5.2 LTS.
- Django REST Framework.
- Django Channels.
- Celery.
- RabbitMQ.
- Redis.
- PostgreSQL.
- Next.js.
- React.
- TypeScript.
- OpenAPI.
- Playwright.
- pytest.
- Docker Compose.

---

# 7. Arquitectura general

```text
CLI / API local
      |
      v
WorkOrderService
      |
      v
OrchestratorGraph
      |
      v
HarnessRunner
  |-- AgentRegistry
  |-- ToolRegistry
  |-- SkillRegistry
  |-- PolicyEngine
  |-- ApprovalGate
  |-- SandboxManager
  |-- ContextManager
  |-- MemoryGate
  |-- BudgetManager
  |-- ValidatorChain
  |-- ArtifactManager
  |-- StateStore
  `-- Observability
      |
      +--> Proyecto autorizado
      +--> Run autorizado
      +--> Herramientas seguras
      +--> Agentes
      +--> Artefactos
      +--> Evidencias
      +--> Logs
      `--> Reporte final
```

---

# 8. Componentes principales

## 8.1 CLI

Debe permitir:

```bash
factory init
factory validate-work-order path/to/work_order.json
factory run path/to/work_order.json
factory resume RUN_ID
factory status RUN_ID
factory inspect RUN_ID
factory approve RUN_ID APPROVAL_ID
factory reject RUN_ID APPROVAL_ID
factory verify RUN_ID
factory report RUN_ID
factory list-agents
factory list-tools
factory list-runs
factory clean RUN_ID
```

## 8.2 WorkOrderService

Responsabilidades:

- cargar la orden;
- validar schema;
- normalizar campos;
- calcular hash;
- clasificar riesgo;
- identificar aprobaciones;
- crear estado inicial;
- rechazar entradas inválidas.

## 8.3 OrchestratorGraph

Responsabilidades:

- construir el grafo SDD;
- decidir la siguiente fase;
- seleccionar agente;
- invocar el arnés;
- detenerse ante estados finales;
- conservar estado;
- mantener trazabilidad;
- generar handoff.

No puede:

- ejecutar herramientas;
- modificar archivos del proyecto;
- ignorar gates;
- crear resultados falsos.

## 8.4 HarnessRunner

Secuencia obligatoria:

1. Validar `CycleState`.
2. Resolver `AgentSpec`.
3. Verificar políticas.
4. Verificar allowlist.
5. Verificar aprobación.
6. Preparar sandbox.
7. Cargar memoria.
8. Cargar contexto.
9. Ejecutar herramientas.
10. Ejecutar agente.
11. Validar salida.
12. Persistir evidencia.
13. Registrar consumo.
14. Actualizar estado.
15. Devolver `AgentResult`.

## 8.5 AgentRegistry

Debe soportar:

- registro versionado;
- búsqueda por ID;
- habilitación;
- deshabilitación;
- validación de duplicados;
- carga desde YAML o JSON;
- control de versiones;
- hash del spec.

## 8.6 ToolRegistry

Debe mantener:

- propósito;
- versión;
- permisos;
- comando o adaptador;
- timeout;
- reintentos;
- efectos;
- acceso de red;
- necesidad de sandbox;
- esquemas de entrada y salida.

## 8.7 SkillRegistry

Un skill debe representar una capacidad determinista y reutilizable.

Ejemplos:

- validar OpenAPI;
- ejecutar pytest;
- calcular cobertura;
- analizar migraciones;
- generar ERD;
- comprobar restricciones `CHECK`;
- validar rutas;
- construir matriz de trazabilidad.

## 8.8 PolicyEngine

Debe decidir:

- permitir;
- denegar;
- solicitar aprobación;
- degradar a dry-run;
- limitar presupuesto;
- limitar tiempo;
- bloquear red;
- bloquear filesystem.

## 8.9 ApprovalGate

Debe:

- crear solicitud;
- persistir estado;
- generar ID;
- esperar aprobación;
- validar identidad;
- registrar fecha;
- registrar motivo;
- permitir reanudación;
- impedir reutilización.

## 8.10 SandboxManager

Debe:

- crear directorio aislado;
- validar rutas;
- copiar inputs;
- montar proyecto en modo controlado;
- impedir escape mediante `..`;
- impedir symlinks maliciosos;
- limitar procesos;
- limitar tiempo;
- limitar red;
- limpiar de forma segura.

## 8.11 ContextManager

Debe:

- indexar fuentes autorizadas;
- fragmentar;
- deduplicar;
- hashear;
- recuperar;
- producir `context-pack.json`;
- producir `context-pack.md`;
- producir `evidence-register.json`;
- mantener evidencia por ciclo.

## 8.12 MemoryGate

Capas:

- global;
- proyecto;
- agente.

Cada entrada debe incluir:

```text
memory_id
scope
content
source
evidence
created_at
expires_at
ttl
confidence
risk
approved
rollback_reference
```

## 8.13 BudgetManager

Debe controlar:

- tokens;
- herramientas;
- tiempo;
- reintentos;
- costo;
- almacenamiento;
- tamaño de artefactos.

Debe bloquear cuando se supera el presupuesto.

## 8.14 ValidatorChain

Orden obligatorio:

1. SchemaValidator.
2. EvidenceValidator.
3. PolicyValidator.
4. SafetyValidator.
5. ConsistencyValidator.
6. CoverageValidator.
7. BudgetValidator.
8. ToolOutputValidator.
9. FinalFormatValidator.

## 8.15 ArtifactManager

Debe:

- crear artefactos;
- validar nombre;
- validar schema;
- calcular hash;
- impedir sobrescritura histórica;
- mantener versiones;
- indexar referencias;
- generar manifest.

## 8.16 StateStore

Debe persistir:

- run;
- ciclo;
- fase;
- tarea;
- agente;
- artefactos;
- aprobaciones;
- errores;
- presupuesto;
- evidencia;
- hashes.

## 8.17 Observability

Debe generar:

- logs de run;
- logs de agentes;
- logs de herramientas;
- métricas;
- estados;
- traces;
- ledger;
- errores;
- resumen.

---

# 9. Contratos de datos

## 9.1 WorkOrder

```json
{
  "schema_version": "2.0",
  "work_order_id": "WO-001",
  "project_id": "PROJECT-001",
  "objective": "Objetivo verificable",
  "work_type": "analysis",
  "scope": {
    "include": [],
    "exclude": []
  },
  "inputs": [
    {
      "input_id": "IN-001",
      "path": "docs/spec.md",
      "trust": "trusted",
      "classification": "internal"
    }
  ],
  "constraints": {
    "network": "deny_by_default",
    "sandbox_required": true,
    "dry_run": true,
    "risk_level": "low",
    "max_retries": 2,
    "max_cost": 0,
    "max_latency_seconds": 900
  },
  "expected_outputs": [],
  "approval_required_for": [
    "deploy",
    "merge",
    "secret_access",
    "external_write",
    "database_write",
    "infrastructure_change",
    "cost_increase"
  ]
}
```

Reglas:

- `additionalProperties=false`.
- IDs no vacíos.
- objetivo obligatorio.
- `include` y `exclude` no pueden contradecirse.
- riesgo debe pertenecer al enum.
- presupuesto no negativo.
- outputs esperados obligatorios.
- inputs deben existir o declararse remotos.
- rutas deben ser relativas al proyecto.

## 9.2 CycleState

```json
{
  "run_id": "RUN-001",
  "cycle_id": "CYCLE-001",
  "task_id": "TASK-001",
  "project_id": "PROJECT-001",
  "phase": "SPECIFY",
  "status": "running",
  "input_hash": "...",
  "spec_hash": "...",
  "artifact_hashes": {},
  "policy_version": "2.0.0",
  "tool_registry_version": "2.0.0",
  "agent_registry_version": "2.0.0",
  "memory_version": "1",
  "evidence": [],
  "outputs": [],
  "incidents": [],
  "budget": {},
  "approval": null
}
```

Estados intermedios:

```text
pending
running
blocked
validating
waiting_approval
```

Estados finales:

```text
complete
needs_user_input
not_answerable
error
```

## 9.3 AgentSpec

```json
{
  "agent_id": "agent.spec_detallada",
  "version": "2.0.0",
  "responsibility": "Crear especificaciones verificables",
  "allowed_tools": [
    "tool.read_file",
    "tool.write_artifact"
  ],
  "forbidden_actions": [
    "deploy",
    "merge"
  ],
  "budget": {
    "max_tool_calls": 10,
    "max_seconds": 600
  },
  "required_gates": [
    "schema",
    "evidence",
    "consistency"
  ]
}
```

## 9.4 ToolSpec

```json
{
  "tool_id": "tool.read_file",
  "version": "1.0.0",
  "purpose": "Leer archivos autorizados",
  "permissions": [
    "filesystem.read"
  ],
  "side_effects": [],
  "network": false,
  "sandbox_required": true,
  "timeout_seconds": 30,
  "max_retries": 1,
  "input_schema": {},
  "output_schema": {}
}
```

## 9.5 SkillSpec

```json
{
  "skill_id": "skill.validate_openapi",
  "version": "1.0.0",
  "tool_id": "tool.openapi_validate",
  "deterministic": true,
  "cacheable": true,
  "required_gates": [
    "tool_output",
    "final_format"
  ]
}
```

## 9.6 AgentResult

```json
{
  "run_id": "RUN-001",
  "cycle_id": "CYCLE-001",
  "agent_id": "agent.spec_detallada",
  "status": "complete",
  "output": {},
  "validation_report": {},
  "artifact_hashes": {},
  "log_references": [],
  "consumption": {
    "tool_calls": 1,
    "duration_ms": 100
  }
}
```

---

# 10. Agentes iniciales

## 10.1 `agent.spec_detallada`

Responsabilidad:

- especificación;
- aclaraciones;
- casos de uso;
- flujos;
- criterios de aceptación.

No implementa.

## 10.2 `agent.context_rag`

Responsabilidad:

- recuperar contexto;
- registrar fuentes;
- construir evidencia;
- evitar alucinaciones.

No inventa fuentes.

## 10.3 `agent.architect_plan`

Responsabilidad:

- arquitectura;
- contratos;
- ADR;
- dependencias;
- tareas;
- riesgos.

No despliega.

## 10.4 `agent.ui_web_modern`

Responsabilidad:

- diseño;
- UX;
- accesibilidad;
- responsive;
- catálogo de pantallas.

No define reglas de negocio.

## 10.5 `agent.api_security_docs`

Responsabilidad:

- endpoints;
- OpenAPI;
- permisos;
- seguridad;
- códigos de error.

No usa secretos reales.

## 10.6 `agent.implementacion_doc_code`

Responsabilidad:

- implementar tareas aprobadas;
- modificar solo dentro del sandbox;
- producir reportes.

No altera alcance.

## 10.7 `agent.tests_coverage`

Responsabilidad:

- ejecutar pruebas;
- calcular cobertura;
- validar restricciones;
- generar reportes reales.

No inventa resultados.

## 10.8 `agent.qa_checklist`

Responsabilidad:

- revisar consistencia;
- verificar conteos;
- bloquear contradicciones;
- mantener gates.

## 10.9 `agent.doc_tecnica_detalle`

Responsabilidad:

- documentación;
- handoff;
- manuales;
- reportes.

No oculta errores.

## 10.10 `agent.security_policy`

Responsabilidad:

- permisos;
- secretos;
- dependencias;
- amenazas;
- acciones sensibles.

## 10.11 `agent.token_billing`

Responsabilidad:

- ledger;
- tokens;
- llamadas;
- costos;
- latencia.

## 10.12 `agent.observability_sre`

Responsabilidad:

- logs;
- métricas;
- operabilidad;
- recuperación;
- estado.

---

# 11. Herramientas iniciales

## 11.1 Filesystem

- `tool.read_file`.
- `tool.list_files`.
- `tool.write_artifact`.
- `tool.create_directory`.
- `tool.copy_to_sandbox`.
- `tool.hash_file`.

## 11.2 Validación

- `tool.validate_json_schema`.
- `tool.validate_openapi`.
- `tool.validate_markdown`.
- `tool.validate_yaml`.
- `tool.validate_sql`.
- `tool.validate_paths`.

## 11.3 Código

- `tool.ruff_check`.
- `tool.pyright`.
- `tool.pytest`.
- `tool.coverage`.
- `tool.eslint`.
- `tool.typescript_check`.
- `tool.vitest`.
- `tool.playwright`.

## 11.4 Seguridad

- `tool.gitleaks`.
- `tool.semgrep`.
- `tool.trivy`.
- `tool.dependency_audit`.
- `tool.secret_scan`.

## 11.5 Datos

- `tool.inspect_migrations`.
- `tool.inspect_schema`.
- `tool.count_tables`.
- `tool.count_check_constraints`.
- `tool.generate_erd`.

## 11.6 Git

Permitido en MVP:

- status;
- diff;
- log;
- branch local.

Bloqueado sin aprobación:

- push;
- merge;
- tag remoto;
- force;
- reset destructivo.

---

# 12. Modelo de permisos

Permisos previstos:

```text
filesystem.read
filesystem.write_artifact
filesystem.write_project
process.execute_registered
network.read
network.write
database.read_metadata
database.write
git.read
git.write_local
git.write_remote
secret.read
deploy.execute
infrastructure.modify
billing.increase
```

Regla:

- Todo permiso no declarado se considera denegado.
- Toda acción sensible requiere aprobación.
- Cada agente recibe el mínimo necesario.

---

# 13. Ciclo SDD

| Orden | Fase | Salida |
|---:|---|---|
| 1 | Intake | `work_order.json` |
| 2 | Specify | `spec.md` |
| 3 | Clarify | `clarifications.md` |
| 4 | Checklist | `checklist.md` |
| 5 | Context | `context-pack.json` |
| 6 | Plan | `plan.md` |
| 7 | Plan Validation | `security-review.md` |
| 8 | Tasks | `tasks.md` |
| 9 | Analyze | `analyze-report.json` |
| 10 | Implement | código y `implementation-report.md` |
| 11 | Validate | reportes reales |
| 12 | Human Gate | aprobación o bloqueo |
| 13 | Observe | ledger y métricas |
| 14 | Close | `final-report.json` |

---

# 14. Estados de tarea

```text
BACKLOG
READY
ANALYSIS
DESIGN
IMPLEMENTATION
REVIEW
TEST
ACCEPTANCE
DONE
BLOCKED
```

Una tarea solo pasa a `READY` si contiene:

- objetivo;
- actor;
- alcance;
- reglas;
- datos;
- API;
- interfaz;
- pruebas;
- riesgos;
- dependencias;
- criterios de aceptación.

---

# 15. Artefactos obligatorios por run

```text
work_order.json
state.json
spec.md
clarifications.md
checklist.md
context-pack.json
context-pack.md
evidence-register.json
plan.md
contracts.md
tasks.md
analyze-report.json
implementation-report.md
test-plan.md
test-report.md
coverage-report.json
security-review.md
validation-report.json
traceability-matrix.md
billing-ledger.json
artifact-manifest.json
RUN_STATE.md
DECISIONS.md
ERRORS.md
final-report.json
CHECKLIST_APLICADO.md
```

Cada artefacto debe tener:

- ID;
- versión;
- fecha;
- hash;
- agente;
- fase;
- schema;
- relación con la orden;
- evidencia.

---

# 16. Estructura del repositorio

```text
factory-arnes-sdd/
├── factory/
│   ├── cli/
│   ├── orchestrator/
│   ├── harness/
│   ├── agents/
│   ├── registries/
│   ├── tools/
│   ├── skills/
│   ├── policies/
│   ├── approvals/
│   ├── sandbox/
│   ├── validators/
│   ├── context/
│   ├── memory/
│   ├── artifacts/
│   ├── state/
│   ├── budgets/
│   ├── observability/
│   ├── schemas/
│   └── common/
├── config/
│   ├── agents/
│   ├── tools/
│   ├── skills/
│   └── policies/
├── docs/
│   ├── architecture/
│   ├── requirements/
│   ├── security/
│   ├── testing/
│   ├── operations/
│   └── adr/
├── examples/
│   ├── work_orders/
│   └── projects/
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── security/
│   ├── negative/
│   └── e2e/
├── runs/
├── scripts/
├── pyproject.toml
├── uv.lock
├── Dockerfile
├── docker-compose.yml
├── .env.example
└── README.md
```

---

# 17. Persistencia local

Tablas internas sugeridas:

```text
projects
runs
cycles
tasks
agents
tools
skills
artifacts
evidence
approvals
incidents
budgets
consumption
memory_entries
context_entries
validation_results
tool_executions
agent_executions
```

Reglas:

- Cada run pertenece a un proyecto.
- Cada ciclo pertenece a un run.
- Cada artefacto pertenece a un ciclo.
- Cada evidencia tiene hash.
- Cada aprobación es inmutable.
- Cada ejecución registra duración y resultado.
- Cada memoria tiene TTL.

---

# 18. Observabilidad

## 18.1 Archivos

```text
log.jsonl
agent-logs/*.jsonl
tool-logs/*.jsonl
billing-ledger.json
state.json
metrics.json
trace.jsonl
```

## 18.2 Eventos mínimos

```text
run.created
run.started
run.blocked
run.completed
run.failed
cycle.started
cycle.completed
agent.started
agent.completed
agent.failed
tool.requested
tool.allowed
tool.denied
tool.started
tool.completed
tool.failed
gate.passed
gate.failed
approval.requested
approval.granted
approval.rejected
artifact.created
artifact.validated
memory.proposed
memory.approved
budget.warning
budget.exceeded
```

---

# 19. Seguridad

## 19.1 Amenazas mínimas

- Path traversal.
- Symlink escape.
- Shell injection.
- Command injection.
- Prompt injection.
- Herramientas no registradas.
- Acceso no autorizado.
- Filtración de secretos.
- Sobrescritura de evidencia.
- Manipulación de logs.
- Reutilización de aprobaciones.
- Escalamiento de permisos.
- Red externa no autorizada.
- Exceso de costo.
- Reintentos infinitos.
- Artefactos falsos.
- Pruebas simuladas.
- Cobertura inventada.

## 19.2 Controles

- rutas normalizadas;
- allowlist;
- schemas;
- firmas;
- hashes;
- sandbox;
- timeouts;
- límites;
- redacción;
- append-only;
- aprobación inmutable;
- validadores independientes;
- pruebas negativas.

---

# 20. Presupuesto

Debe controlar:

```text
max_tool_calls
max_agent_calls
max_seconds
max_retries
max_input_tokens
max_output_tokens
max_storage_bytes
max_cost
```

Estados:

```text
normal
warning
blocked
exceeded
```

Cuando se supera un límite:

- detener;
- registrar;
- conservar evidencia;
- devolver `needs_user_input` o `error`.

---

# 21. Pruebas obligatorias de la fábrica

## 21.1 Unitarias

- schemas;
- políticas;
- rutas;
- hashes;
- registros;
- presupuesto;
- estados;
- validadores.

## 21.2 Integración

- CLI a Orchestrator.
- Orchestrator a Harness.
- Harness a Agent.
- Harness a Tool.
- Tool a Artifact.
- Validators a State.
- Approval a Resume.

## 21.3 Negativas

1. Orden inválida.
2. Propiedad adicional.
3. Ruta fuera del sandbox.
4. Symlink malicioso.
5. Herramienta no allowlisted.
6. Agente inexistente.
7. Presupuesto excedido.
8. Timeout.
9. Artefacto vacío.
10. Hash inconsistente.
11. Prueba sin ejecución.
12. Cobertura falsa.
13. Aprobación reutilizada.
14. Red no autorizada.
15. Escritura externa.
16. Secreto detectado.
17. Gate fallido.
18. Reanudación inválida.
19. Estado corrupto.
20. Memoria sin evidencia.

## 21.4 E2E

- Orden válida completa.
- Orden inválida rechazada.
- Run bloqueado por aprobación.
- Run reanudado.
- Run fallido.
- Run recuperado.
- Dos proyectos diferentes con outputs distintos.

---

# 22. Criterios de aceptación de la fábrica

| ID | Criterio |
|---|---|
| FAC-AC-001 | Una orden inválida se rechaza antes de implementar. |
| FAC-AC-002 | Todos los agentes pasan por el arnés. |
| FAC-AC-003 | Una herramienta no allowlisted se bloquea. |
| FAC-AC-004 | Una escritura fuera del sandbox se bloquea. |
| FAC-AC-005 | `needs_user_input` detiene el run. |
| FAC-AC-006 | Un gate fallido impide `complete`. |
| FAC-AC-007 | Los artefactos tienen contenido real. |
| FAC-AC-008 | Todos los artefactos tienen hash. |
| FAC-AC-009 | Las pruebas incluyen comando y exit code. |
| FAC-AC-010 | La cobertura procede de ejecución real. |
| FAC-AC-011 | El ledger registra solo consumo real. |
| FAC-AC-012 | La evidencia histórica no se sobrescribe. |
| FAC-AC-013 | La memoria puede revertirse. |
| FAC-AC-014 | El estado puede recuperarse. |
| FAC-AC-015 | Dos proyectos generan planes distintos. |
| FAC-AC-016 | Un secreto detectado bloquea el ciclo. |
| FAC-AC-017 | Una aprobación no puede reutilizarse. |
| FAC-AC-018 | El reporte final distingue éxito, bloqueo y error. |
| FAC-AC-019 | El pipeline ejecuta pruebas, lint y tipado. |
| FAC-AC-020 | Docker permite iniciar la fábrica localmente. |

---

# 23. Entregables por incremento

## Incremento 1 — Fundaciones

- repositorio;
- CLI;
- Pydantic schemas;
- SQLite;
- logging;
- configuración;
- pruebas.

## Incremento 2 — Registros y políticas

- AgentRegistry;
- ToolRegistry;
- SkillRegistry;
- PolicyEngine;
- pruebas.

## Incremento 3 — Orquestador y arnés

- OrchestratorGraph;
- HarnessRunner;
- ciclo mínimo;
- pruebas.

## Incremento 4 — Sandbox y herramientas

- SandboxManager;
- filesystem seguro;
- herramientas controladas;
- pruebas negativas.

## Incremento 5 — Contexto y memoria

- ContextManager;
- MemoryGate;
- evidencia;
- TTL;
- rollback.

## Incremento 6 — Validadores

- ValidatorChain completo;
- gates;
- reportes.

## Incremento 7 — Observabilidad y presupuesto

- logs;
- métricas;
- ledger;
- BudgetManager;
- recuperación.

## Incremento 8 — Agentes

- agentes iniciales;
- salidas derivadas;
- contratos.

## Incremento 9 — Ciclo SDD completo

- 14 fases;
- artefactos;
- aprobación;
- cierre.

## Incremento 10 — Madurez

- Docker;
- CI;
- seguridad;
- documentación;
- dos proyectos de demostración.

---

# 24. Definition of Done de una tarea

Una tarea está terminada cuando:

- tiene código;
- tiene tipado;
- tiene pruebas;
- tiene logs;
- tiene documentación;
- tiene manejo de errores;
- respeta sandbox;
- respeta permisos;
- tiene evidencia;
- tiene trazabilidad;
- no introduce regresiones;
- pasa lint;
- pasa tipado;
- pasa seguridad;
- pasa aceptación.

---

# 25. Definition of Done de la fábrica

La fábrica está terminada cuando:

1. Puede recibir una orden válida.
2. Puede rechazar una orden inválida.
3. Puede crear un run.
4. Puede ejecutar el ciclo SDD.
5. Puede detenerse.
6. Puede reanudarse.
7. Puede invocar agentes mediante el arnés.
8. Puede bloquear herramientas.
9. Puede ejecutar herramientas reales.
10. Puede generar artefactos.
11. Puede validar artefactos.
12. Puede conservar evidencia.
13. Puede controlar presupuesto.
14. Puede registrar costos.
15. Puede generar reportes.
16. Puede operar dentro de Docker.
17. Puede superar pruebas negativas.
18. Puede manejar dos proyectos distintos.
19. Puede preparar la aplicación VALORANT.
20. No puede ejecutar efectos sensibles sin aprobación.

---

# 26. Restricción de la aplicación objetivo

La fábrica debe tratar los siguientes valores como mínimos operativos de la aplicación VALORANT:

| Elemento | Mínimo |
|---|---:|
| Casos de uso funcionales | 10 |
| Flujos ejecutables | 30 |
| Tablas físicas | 40 |
| Endpoints REST | 40 |
| Pantallas navegables | 30 |
| Reglas aplicadas | 60 |
| Restricciones `CHECK` activas | 100 |

El cierre debe bloquearse si:

```text
casos_aceptados < 10
flujos_aprobados < 30
tablas_probadas < 40
endpoints_probados < 40
pantallas_probadas < 30
reglas_probadas < 60
checks_probados < 100
```

---

# 27. Primera orden de trabajo recomendada

```json
{
  "schema_version": "2.0",
  "work_order_id": "WO-FACTORY-BOOTSTRAP-001",
  "project_id": "FACTORY-ARNES-SDD",
  "objective": "Construir el Incremento 1 de la nueva fábrica ARNES/SDD en Python",
  "work_type": "implementation",
  "scope": {
    "include": [
      "estructura del repositorio",
      "CLI",
      "schemas",
      "persistencia SQLite",
      "logging",
      "configuración",
      "pruebas unitarias"
    ],
    "exclude": [
      "deploy",
      "merge",
      "red externa",
      "secretos",
      "infraestructura externa"
    ]
  },
  "inputs": [
    {
      "input_id": "IN-001",
      "path": "ESPECIFICACION_COMPLETA_NUEVA_FABRICA_ARNES_SDD_PYTHON.md",
      "trust": "trusted",
      "classification": "internal"
    }
  ],
  "constraints": {
    "network": "deny_by_default",
    "sandbox_required": true,
    "dry_run": false,
    "risk_level": "low",
    "max_retries": 2,
    "max_cost": 0,
    "max_latency_seconds": 1800
  },
  "expected_outputs": [
    "pyproject.toml",
    "factory/cli",
    "factory/schemas",
    "factory/state",
    "tests/unit",
    "README.md",
    "implementation-report.md"
  ],
  "approval_required_for": [
    "deploy",
    "merge",
    "secret_access",
    "external_write",
    "database_write",
    "infrastructure_change",
    "cost_increase"
  ]
}
```

---

# 28. Prompt maestro para Codex

```text
Construye una nueva fábrica ARNES/SDD completamente en Python siguiendo esta
especificación como fuente de verdad.

No construyas todavía la aplicación VALORANT.

Empieza por el Incremento 1.

Reglas:
- Python 3.13.
- Pydantic.
- Typer.
- structlog.
- pytest.
- Ruff.
- Pyright.
- SQLite para el MVP.
- Ningún agente fuera de HarnessRunner.
- Ninguna herramienta fuera del ToolRegistry.
- Denegar por defecto.
- Sandbox obligatorio.
- Sin shell libre.
- Sin red por defecto.
- Sin deploy ni merge.
- Sin secretos.
- Sin datos productivos.
- Pruebas reales.
- Cobertura real.
- Evidencia con hashes.
- Artefactos versionados.
- Estado recuperable.
- Gates independientes.

Antes de escribir código:
1. genera el árbol del repositorio;
2. genera ADR-001;
3. genera el backlog;
4. genera el plan de pruebas;
5. genera el threat model;
6. genera el plan del Incremento 1.

Después implementa el Incremento 1.

Al finalizar:
- ejecuta Ruff;
- ejecuta Pyright;
- ejecuta pytest;
- genera cobertura;
- informa archivos;
- informa comandos;
- informa resultados;
- informa brechas;
- no avances al Incremento 2 si falla un gate.
```

---

# 29. Estado inicial esperado

```text
Casos de uso del producto especificados: 10
Flujos especificados: 30
Tablas especificadas: 40
Endpoints especificados: 40
Pantallas especificadas: 30
Reglas especificadas: 60
CHECK especificados: 100

Fábrica implementada: 0 %
Aplicación implementada: 0 %
```

---

# 30. Resultado esperado del primer MVP

Al finalizar el MVP de la fábrica debe ser posible ejecutar:

```bash
factory validate-work-order examples/work_orders/bootstrap.json
factory run examples/work_orders/bootstrap.json
factory status RUN_ID
factory inspect RUN_ID
factory verify RUN_ID
factory report RUN_ID
```

Y obtener:

- run creado;
- estado persistido;
- agente invocado por arnés;
- herramientas controladas;
- artefactos generados;
- hashes;
- logs;
- validaciones;
- reporte final;
- bloqueo correcto de acciones no autorizadas.
