# Diseño de base de datos (PostgreSQL)

## Entidades principales

### branches
- **id** (PK)
- **name** (unique)
- **address**
- **phone**
- **created_at**

### roles
- **id** (PK)
- **name** (unique)

### users
- **id** (PK)
- **email** (unique)
- **full_name**
- **hashed_password**
- **is_active**
- **role_id** (FK → roles.id)
- **branch_id** (FK → branches.id)

### customers
- **id** (PK)
- **first_names**
- **last_names**
- **national_id** (unique)
- **phone**
- **location** (link o coordenadas)
- **created_at**

### customer_references (4 obligatorias por cliente)
- **id** (PK)
- **customer_id** (FK → customers.id)
- **full_name**
- **phone**
- **relationship_label**

### co_signers (opcional)
- **id** (PK)
- **customer_id** (FK → customers.id, unique)
- **full_name**
- **national_id**
- **phone**

### products
- **id** (PK)
- **name**
- **sku** (unique, opcional)
- **reference_price**

### inventory_items
- **id** (PK)
- **branch_id** (FK → branches.id)
- **product_id** (FK → products.id)
- **quantity**

### credits
- **id** (PK)
- **customer_id** (FK → customers.id)
- **branch_id** (FK → branches.id)
- **total_amount** (manual, sin interés)
- **term_months**
- **start_date**
- **status**
- **created_at**

### credit_items
- **id** (PK)
- **credit_id** (FK → credits.id)
- **product_id** (FK → products.id, nullable)
- **description** (nullable)
- **quantity**
- **price** (editable)
- **affects_inventory** (bool)

### credit_installments
- **id** (PK)
- **credit_id** (FK → credits.id)
- **installment_number**
- **due_date**
- **amount** (total_amount / term_months)
- **paid_amount**
- **status** (pending/paid)

### payments
- **id** (PK)
- **credit_id** (FK → credits.id)
- **installment_id** (FK → credit_installments.id)
- **collector_user_id** (FK → users.id)
- **amount**
- **payment_method**
- **paid_at**

## Reglas de mora
- **Días 6 a 30:** 0.33% diario
- **Días 31 a 180:** 10% fijo + 0.067% diario
- **Desde día 181:** 22% fijo

La mora se calcula sobre el saldo pendiente por cuota y se genera de forma automática en reportes.
