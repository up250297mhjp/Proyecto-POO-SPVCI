-- Notas del equipo. Antes iban sin comentar y MySQL no podia ejecutar el archivo.
-- Habia dos formas de armar el detalle (llave compuesta o un id propio).
-- Se dejo la llave compuesta (orderID, productoID), una sola vez.
-- La tabla de articulos es la del proyecto POO:
--   productos(productoID, descripcion, precio, stock)
-- order_details.orderID es ON DELETE RESTRICT: MySQL no borra la orden
-- si todavia tiene renglones. El programa avisa, borra primero el detalle
-- y despues la orden, y regresa el stock.

CREATE DATABASE IF NOT EXISTS spvci
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_spanish_ci;

USE spvci;

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS order_details;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS productos;
DROP TABLE IF EXISTS employees;
SET FOREIGN_KEY_CHECKS = 1;

CREATE TABLE employees (
  employeeID int AUTO_INCREMENT PRIMARY KEY,
  last_name varchar(20),
  first_name varchar(10),
  birth_date datetime,
  hire_date datetime
);

CREATE TABLE productos (
  productoID int AUTO_INCREMENT PRIMARY KEY,
  descripcion varchar(100) NOT NULL,
  precio decimal(12,2) NOT NULL,
  stock int NOT NULL DEFAULT 0,
  CONSTRAINT ck_producto_precio CHECK (precio >= 0),
  CONSTRAINT ck_producto_stock CHECK (stock >= 0)
);

CREATE TABLE orders (
  orderID int AUTO_INCREMENT PRIMARY KEY,
  employeeID int NOT NULL,
  order_date date NOT NULL,
  CONSTRAINT ord_emp FOREIGN KEY (employeeID) REFERENCES employees (employeeID)
);

CREATE TABLE order_details (
  orderID int NOT NULL,
  productoID int NOT NULL,
  price decimal(12,2) NOT NULL,
  quantity smallint NOT NULL,
  PRIMARY KEY (orderID, productoID),
  CONSTRAINT ck_detalle_cantidad CHECK (quantity > 0),
  CONSTRAINT ck_detalle_precio CHECK (price >= 0),
  CONSTRAINT ord_det FOREIGN KEY (orderID) REFERENCES orders (orderID)
    ON UPDATE RESTRICT
    ON DELETE RESTRICT,
  CONSTRAINT det_pro FOREIGN KEY (productoID) REFERENCES productos (productoID)
    ON UPDATE RESTRICT
    ON DELETE RESTRICT
);

INSERT INTO employees (employeeID, last_name, first_name, birth_date, hire_date) VALUES
(1, 'Davolio', 'Nancy', '1968-12-08 00:00:00', '1992-05-01 00:00:00'),
(2, 'Fuller', 'Andrew', '1952-02-19 00:00:00', '1992-08-14 00:00:00'),
(3, 'Leverling', 'Janet', '1963-08-30 00:00:00', '1992-04-01 00:00:00');

INSERT INTO productos (productoID, descripcion, precio, stock) VALUES
(1, 'Mica cristal templado iPhone 13', 120.00, 30),
(2, 'Cargador USB-C 20 W', 280.00, 24),
(3, 'Funda silicon Galaxy A54', 150.00, 15),
(4, 'Cable Lightning 1 m', 120.00, 18),
(5, 'Audifonos Bluetooth TWS', 390.00, 9);

-- Orden 1: 2 * 120 = 240   Nancy
-- Orden 2: 1 * 280 + 2 * 150 = 580   Andrew
-- Orden 3: 3 * 120 = 360   Nancy
-- Orden 4: 1 * 390 = 390   Janet
-- Orden 5: 1 * 120 = 120   Andrew
INSERT INTO orders (orderID, employeeID, order_date) VALUES
(1, 1, '2026-11-29'),
(2, 2, '2026-11-30'),
(3, 1, '2026-12-01'),
(4, 3, '2026-12-02'),
(5, 2, '2026-12-03');

INSERT INTO order_details (orderID, productoID, price, quantity) VALUES
(1, 1, 120.00, 2),
(2, 2, 280.00, 1),
(2, 3, 150.00, 2),
(3, 4, 120.00, 3),
(4, 5, 390.00, 1),
(5, 1, 120.00, 1);

SELECT o.orderID, CONCAT(e.first_name, ' ', e.last_name) AS empleado,
       SUM(d.quantity * d.price) AS venta
FROM orders o
INNER JOIN employees e ON e.employeeID = o.employeeID
INNER JOIN order_details d ON d.orderID = o.orderID
GROUP BY o.orderID, e.first_name, e.last_name
ORDER BY o.orderID;
