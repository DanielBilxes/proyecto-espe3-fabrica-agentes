# Threat model — Incremento 1

## Método y activos

Análisis STRIDE liviano. Activos: órdenes de trabajo, hashes, estado SQLite, logs,
ruta del proyecto y resultado de validación. Adversarios: autor de una orden
maliciosa, usuario local accidental y proceso local con acceso al workspace.

## Límites de confianza

```text
Orden no confiable -> validación/confín de rutas -> dominio confiable
                                               -> SQLite y JSONL locales
```

## Amenazas y controles

| ID | Amenaza | Categoría | Control del Incremento 1 | Verificación |
|---|---|---|---|---|
| TM-01 | `../` o ruta absoluta escapa del proyecto | Tampering | normalización, resolución y `relative_to` | pruebas negativas |
| TM-02 | symlink local apunta fuera del proyecto | Elevation | resolución del destino antes de leer | prueba con symlink si el SO lo permite |
| TM-03 | propiedades ocultas alteran semántica | Tampering | `extra="forbid"` en todos los modelos | prueba de schema |
| TM-04 | JSON enorme agota memoria | DoS | límite de bytes antes de parsear | prueba de tamaño |
| TM-05 | scope incluye y excluye lo mismo | Repudiation | validador de contradicciones | prueba de dominio |
| TM-06 | input local inexistente se acepta | Spoofing | comprobación contextual de existencia | prueba negativa |
| TM-07 | misma orden cambia bajo el mismo ID | Tampering | JSON canónico, SHA-256 y conflicto en DB | prueba de persistencia |
| TM-08 | SQL injection mediante IDs | Tampering | consultas parametrizadas | revisión y prueba con payload |
| TM-09 | estado huérfano o inconsistente | Tampering | transacciones y foreign keys | prueba de integridad |
| TM-10 | logs no parseables o ambiguos | Repudiation | structlog JSONL con timestamp/nivel/evento | prueba de logging |
| TM-11 | secretos aparecen en eventos | Information disclosure | no registrar contenido completo; solo IDs/hash | revisión de salida |
| TM-12 | CLI afirma ejecutar ciclo SDD | Spoofing | comandos de ejecución no expuestos en I1 | prueba de ayuda CLI |
| TM-13 | shell o red se activan indirectamente | Elevation | no existen adaptadores de proceso/red | inspección arquitectónica |
| TM-14 | DB o logs son modificados por otro proceso local | Tampering | riesgo aceptado temporalmente; permisos host | backlog de endurecimiento |

## Riesgo residual

SQLite y JSONL no son todavía evidencia criptográficamente append-only. Tampoco hay
sandbox de procesos, porque el Incremento 1 no ejecuta procesos de agentes. Estos
riesgos se aceptan únicamente dentro del MVP local y se reevalúan en los incrementos
4, 6 y 7. Un host comprometido queda fuera del modelo de protección actual.

## Gates de seguridad del incremento

- ningún módulo de producción importa clientes HTTP o `subprocess`;
- ninguna ruta controlada por usuario escapa del proyecto;
- no hay credenciales ni `.env` con valores reales;
- las pruebas negativas obligatorias del alcance pasan.

