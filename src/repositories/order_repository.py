import os, sys

from pathlib import Path
# Add the project root so this file can also be run directly.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.models.order import Order
from src.config import get_db_config
from src.repositories.database import Database

COLUMNS = "o.orderID, o.employeeID, o.order_date, CONCAT(e.first_name, ' ', e.last_name) AS employee_name"

class OrderRepository:
    def __init__(self, database: Database) -> None:
        self.db = database

    #1
    def insert(self, order: Order) -> int:
        sql = """
            INSERT INTO orders (employeeID, order_date)
            VALUES (%s, %s)
        """
        _, new_id = self.db.execute_abc(sql, (order.employeeID, order.order_date))
        return new_id

    #2
    # La FK de order_details es ON DELETE RESTRICT.
    # Por eso primero se regresan las piezas al stock y se borran los renglones.
    def delete(self, id: int | str) -> int:
        self.db._asegurar_conexion()
        cursor = self.db.connection.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT productoID, quantity FROM order_details WHERE orderID = %s",
                (int(id),),
            )
            filas = cursor.fetchall()
            for fila in filas:
                cursor.execute(
                    "UPDATE productos SET stock = stock + %s WHERE productoID = %s",
                    (fila["quantity"], fila["productoID"]),
                )
            cursor.execute("DELETE FROM order_details WHERE orderID = %s", (int(id),))
            cursor.execute("DELETE FROM orders WHERE orderID = %s", (int(id),))
            if cursor.rowcount == 0:
                self.db.connection.rollback()
                return 0
            self.db.connection.commit()
            return cursor.rowcount
        except Exception:
            self.db.connection.rollback()
            raise
        finally:
            cursor.close()

    def contar_detalles(self, id: int | str) -> int:
        sql = "SELECT COUNT(*) AS total FROM order_details WHERE orderID = %s"
        rows = self.db.execute_select(sql, (int(id),))
        return rows[0]["total"]

    #3 largo
    def update(self, order: Order) -> int:
        sql = """
            UPDATE orders
                SET employeeID = %s, order_date = %s
            WHERE orderID = %s
        """
        parametros = (order.employeeID, order.order_date, order.orderID,)
        self.db._asegurar_conexion()
        cursor = self.db.connection.cursor()
        try:
            cursor.execute(sql, parametros)
            self.db.connection.commit()
            return cursor.rowcount
        except Exception:
            self.db.connection.rollback()
            raise
        finally:
            cursor.close()

    #4
    def show(self, id: int | str = 0) -> Order | None:
        sql = f"""
            SELECT {COLUMNS}
            FROM orders o
            INNER JOIN employees e ON e.employeeID = o.employeeID
            WHERE o.orderID = %s
        """
        self.db._asegurar_conexion()
        cursor = self.db.connection.cursor(dictionary=True)
        try:
            cursor.execute(sql, (int(id),))
            row = cursor.fetchone()
        finally:
            cursor.close()
        if row is None:
            return None
        return self._to_order(row)

    #5
    def list_all(self) -> list[Order]:
        sql = f"""
            SELECT {COLUMNS}
            FROM orders o
            INNER JOIN employees e ON e.employeeID = o.employeeID
            ORDER BY o.orderID
        """
        rows = self.db.execute_select(sql)
        return [self._to_order(row) for row in rows]

    # La venta de cada orden se calcula en SQL, como DECIMAL.
    def list_with_sale(self) -> list[dict]:
        sql = """
            SELECT o.orderID, o.order_date,
                   CONCAT(e.first_name, ' ', e.last_name) AS employee_name,
                   CAST(SUM(d.quantity * d.price) AS DECIMAL(12,2)) AS venta
            FROM orders o
            INNER JOIN employees e ON e.employeeID = o.employeeID
            LEFT JOIN order_details d ON d.orderID = o.orderID
            GROUP BY o.orderID, o.order_date, e.first_name, e.last_name
            ORDER BY o.orderID
        """
        return self.db.execute_select(sql)

    def list_greater_than(self, monto) -> list[dict]:
        sql = """
            SELECT o.orderID, o.order_date,
                   CONCAT(e.first_name, ' ', e.last_name) AS employee_name,
                   CAST(SUM(d.quantity * d.price) AS DECIMAL(12,2)) AS venta
            FROM orders o
            INNER JOIN employees e ON e.employeeID = o.employeeID
            INNER JOIN order_details d ON d.orderID = o.orderID
            GROUP BY o.orderID, o.order_date, e.first_name, e.last_name
            HAVING SUM(d.quantity * d.price) > %s
            ORDER BY o.orderID
        """
        return self.db.execute_select(sql, (monto,))

    def sale_total(self, id: int | str):
        sql = """
            SELECT CAST(SUM(quantity * price) AS DECIMAL(12,2)) AS venta
            FROM order_details
            WHERE orderID = %s
        """
        rows = self.db.execute_select(sql, (int(id),))
        if not rows:
            return None
        return rows[0]["venta"]

    @staticmethod
    def _to_order(row: dict) -> Order:
        return Order(
            orderID=row["orderID"],
            employeeID=row["employeeID"],
            order_date=row["order_date"],
            employee_name=row.get("employee_name", ""),
        )


def main() -> None:
    db = None
    try:
        db = Database(get_db_config())
        repository = OrderRepository(db)
        order = repository.show(1)
        print(order)
    finally:
        if db is not None:
            db.close()


if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()
    print("\n. . . H e c h o")
