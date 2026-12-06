# SPVCI_5.5

Sistema de Punto de Venta y Control de Inventario (SPVCI), desarrollado en equipo para la materia de Programación Orientada a Objetos.

## Descripción

SPVCI_5.5 es un sistema que permite gestionar las ventas de un negocio y llevar el control de su inventario, aplicando los principios de la Programación Orientada a Objetos.

## Integrantes

- Juan Pablo Muñoz Hernández
- Emiliano Victor Manuel Esparza Rodríguez
- Valeria Gutiérrez Miramontes
- Daniel López Ávila

## Tecnologías

- Python 3
- MySQL (`mysql-connector-python`)
- pandas
- python-dotenv
- Git y GitHub

## Estructura del proyecto

```
Proyecto-POO-SPVCI/
├── conexion.py            # Conexión que usa el MVC (Conexion.conectar)
├── proyecto.py            # Menú anterior
├── proyecto1.py           # Otra versión anterior del menú
├── esquema.sql            # Esquema viejo (no es el del MVC)
├── src/                   # Aplicación MVC (entrada nueva)
│   ├── config.py
│   ├── menu_principal.py
│   ├── menu_product.py
│   ├── menu_employee.py
│   ├── menu_order.py
│   ├── menu_order_detail.py
│   ├── controllers/
│   ├── models/
│   ├── repositories/
│   └── views/
├── sql/
│   ├── all.sql            # Script que hay que cargar
│   └── employees.sql      # Solo la tabla employees, de la práctica MVC
├── requirements.txt
└── README.md
```

## Parte B. Punto de venta con MVC

La aplicación nueva está en `src/`. El arranque es `src/menu_principal.py`. `proyecto.py` y `proyecto1.py` se dejaron como estaban: son el menú de antes.

La base se llama `spvci`. El archivo que hay que cargar es `sql/all.sql`. Crea `employees`, `productos`, `orders` y `order_details`, con datos de prueba.

`esquema.sql` es el script anterior (`productos` con otras columnas, `ventas` y `detalle_venta`). El MVC no lo usa. La tabla de artículos del programa es `productos(productoID, descripcion, precio, stock)`, la misma idea que `proyecto.py`.

### Cómo correrlo

1. Instala las librerías:

   ```bash
   pip install -r requirements.txt
   ```

2. Carga la base:

   ```bash
   mysql -u root -p < sql/all.sql
   ```

3. Copia las credenciales y llena las tuyas. Los nombres son los de `conexion.py`:

   ```bash
   cp .env-example .env
   ```

   `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD` y `DB_NAME`. `DB_NAME` es `spvci`. `conexion.py` también lee `DB_SSL_CA` (si no lo pones, busca `ca.pem`).

4. Desde esta carpeta:

   ```bash
   python src/menu_principal.py
   ```

En la consulta de ventas mayores, escribe `300`. Deben salir la orden 2 ($580.00), la 3 ($360.00) y la 4 ($390.00).

La venta no se guarda: MySQL la calcula con `SUM(quantity * price)` en `DECIMAL(12,2)`. En pantalla se muestran 2 decimales. El monto se manda como `Decimal`, no como `float`.

La cantidad se lee con `int` dentro de `try/except`. No se aceptan números menores a 1. El stock no baja de cero: el `UPDATE` lleva `AND stock >= cantidad` y la tabla tiene `CHECK (stock >= 0)`.

Las bajas son físicas (`DELETE`). En `order_details` la llave hacia `orders` es `ON DELETE RESTRICT`: MySQL no borra la orden si todavía tiene renglones. El programa lo dice en pantalla, borra primero los detalles, regresa el stock y después borra la orden.

### Dónde está cada punto

4. Menú del sistema "Punto de Venta": `src/views/main_view.py` y `src/menu_principal.py`.
5. Altas, bajas, cambios y consultas de una orden: `src/controllers/order_controller.py`, `src/views/order_view.py`, `src/repositories/order_repository.py` y `src/models/order.py`. El campo es `orderID`, igual que en el detalle y en la tabla.
6. Altas, bajas, cambios y consultas del detalle: `src/controllers/order_detail_controller.py`, `src/views/order_detail_view.py`, `src/repositories/order_detail_repository.py` y `src/models/order_detail.py`.
7. Lista de las órdenes: opción 5 del menú principal, `OrderController.list_all`.
8. Lista con la venta de cada orden: opción 6, `list_with_sale` (`SUM` en SQL).
9. Detalle de una orden y su venta total: opción 7, `detail_with_total` (`lineas_de_orden` y `sale_total`).
10. Órdenes con venta mayor a un monto: opción 8, `greater_than`.
11. La orden guarda al empleado que la atendió: `orders.employeeID` y el nombre se muestra en las listas y en la consulta. El menú 2 es el alta y la consulta de empleados.

## Cómo colaborar

1. Haz `git pull` antes de empezar a trabajar.
2. Haz tus cambios y confírmalos con un mensaje claro:
   ```bash
   git add .
   git commit -m "Descripción de lo que hiciste"
   ```
3. Sube tus cambios con `git push`.

> No subas archivos con contraseñas o credenciales (como `.env`).
Saludos
