# Fábrica ARNES/SDD Python

Base local, auditable y segura por defecto de la Fábrica ARNES/SDD 2.0.0. Este
repositorio contiene únicamente el Incremento 1. La aplicación VALORANT no está
implementada.

## Requisitos

- Python 3.13
- dependencias declaradas en `pyproject.toml`

## Uso

```powershell
python -m factory --version
python -m factory init
python -m factory validate-work-order examples/work_orders/bootstrap.json
```

`init` escribe exclusivamente en `.factory/`. `validate-work-order` rechaza JSON
con propiedades adicionales, rutas inseguras, inputs ausentes o restricciones no
admitidas y devuelve un SHA-256 sobre la orden normalizada.

## Gates

```powershell
python -m ruff check .
python -m ruff format --check .
python -m pyright
python -m pytest
python -m pytest --cov=factory --cov-report=term-missing --cov-report=json --cov-fail-under=90
```

El Incremento 2 queda fuera de alcance y no debe iniciarse aunque estos gates pasen.

