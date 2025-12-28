# Estructura del proyecto

```
backend/
├── alembic/
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
├── app/
│   ├── api/
│   │   ├── deps.py
│   │   └── v1/
│   │       ├── router.py
│   │       └── endpoints/
│   ├── core/
│   │   ├── config.py
│   │   └── security.py
│   ├── db/
│   │   ├── base.py
│   │   └── session.py
│   ├── models/
│   ├── schemas/
│   ├── services/
│   └── main.py
├── docs/
│   ├── database_schema.md
│   └── project_structure.md
└── requirements.txt
```

## Capas principales
- **api/**: rutas HTTP y dependencias.
- **core/**: configuración y seguridad (JWT, hashing).
- **db/**: sesión y base declarativa.
- **models/**: entidades SQLAlchemy.
- **schemas/**: modelos Pydantic.
- **services/**: lógica de negocio (amortización, mora).
