# Sistema de crédito, cobranza e inventario

Backend construido con **FastAPI**, **SQLAlchemy**, **PostgreSQL**, **Alembic** y **JWT** bajo un enfoque de arquitectura limpia.

## Requisitos
- Python 3.12
- PostgreSQL

## Configuración rápida
1. Crear base de datos en PostgreSQL.
2. Ajustar `DATABASE_URL` y `SECRET_KEY` si aplica:

```bash
export DATABASE_URL="postgresql+psycopg2://postgres:postgres@localhost:5432/credito"
export SECRET_KEY="super-seguro"
```

3. Instalar dependencias:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

4. Ejecutar migraciones (o usar `create_all` inicial):

```bash
alembic upgrade head
```

5. Levantar el servidor:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Endpoints principales
- **/api/v1/auth/token**: login JWT
- **/api/v1/users**: usuarios
- **/api/v1/branches**: sucursales
- **/api/v1/customers**: clientes con 4 referencias y codeudor opcional
- **/api/v1/products**: productos
- **/api/v1/inventory**: inventario por sucursal
- **/api/v1/credits**: créditos y tabla de amortización automática
- **/api/v1/payments**: pagos y cobranzas
- **/api/v1/reports/overdue**: reporte de mora
- **/api/v1/reports/inventory**: reporte de stock

## Reglas clave de negocio
- La moneda es USD.
- El interés no se calcula.
- El monto total del crédito se ingresa manualmente.
- El sistema divide el total entre el plazo para generar cuotas.

Documentación adicional:
- `docs/database_schema.md`
- `docs/project_structure.md`
