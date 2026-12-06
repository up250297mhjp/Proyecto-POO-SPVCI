import os, sys

from pathlib import Path
# Add the project root so this file can also be run directly.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.models.order_detail import OrderDetail
from src.config import get_db_config
from src.repositories.database import Database

# productoID es la columna real (tabla productos). El alias la deja como productID.
COLUMNS = "orderID, productoID AS productID, price, quantity"

class OrderDetailRepository:
    def __init__(self, database: Database) -> None:
        self.db = database

    #1 Descuenta stock solo si alcanza. Si no, la tabla tampoco acepta stock negativo.
    def insert(self, order_detail: OrderDetail) -> int:
        self.db._asegurar_conexion()
        cursor = self.db.connection.cursor()
        try:
            cursor.execute(
                """UPDATE productos SET stock = stock - %s
                   WHERE productoID = %s AND stock >= %s""",
                (order_detail.quantity, order_detail.productID, order_detail.quantity),
            )
            if cursor.rowcount == 0:
                self.db.connection.rollback()
                raise ValueError("No hay stock suficiente para ese producto")
            sql = """
                INSERT INTO order_details (orderID, productoID, price, quantity)
                VALUES (%s, %s, %s, %s)
            """
            cursor.execute(
                sql,
                (order_detail.orderID, order_detail.productID, order_detail.price, order_detail.quantity),
            )
            self.db.connection.commit()
            return cursor.rowcount
        except Exception:
            self.db.connection.rollback()
            raise
        finally:
            cursor.close()

    #2 Baja de un solo renglon (la llave es orden + producto). El stock regresa.
    def delete(self, order_id: int | str, product_id: int | str) -> int:
        self.db._asegurar_conexion()
        cursor = self.db.connection.cursor(dictionary=True)
        try:
            cursor.execute(
                f"SELECT {COLUMNS} FROM order_details WHERE orderID = %s AND productoID = %s",
                (int(order_id), int(product_id)),
            )
            row = cursor.fetchone()
            if row is None:
                self.db.connection.rollback()
                return 0
            cursor.execute(
                "UPDATE productos SET stock = stock + %s WHERE productoID = %s",
                (row["quantity"], row["productID"]),
            )
            cursor.execute(
                "DELETE FROM order_details WHERE orderID = %s AND productoID = %s",
                (int(order_id), int(product_id)),
            )
            conteo = cursor.rowcount
            self.db.connection.commit()
            return conteo
        except Exception:
            self.db.connection.rollback()
            raise
        finally:
            cursor.close()

    #3 Cambia la cantidad y ajusta el stock con la diferencia.
    def update(self, order_detail: OrderDetail, cantidad_anterior: int) -> int:
        diferencia = order_detail.quantity - cantidad_anterior
        self.db._asegurar_conexion()
        cursor = self.db.connection.cursor()
        try:
            if diferencia > 0:
                cursor.execute(
                    """UPDATE productos SET stock = stock - %s
                       WHERE productoID = %s AND stock >= %s""",
                    (diferencia, order_detail.productID, diferencia),
                )
                if cursor.rowcount == 0:
                    self.db.connection.rollback()
                    raise ValueError("No hay stock suficiente para esa cantidad")
            if diferencia < 0:
                devolver = cantidad_anterior - order_detail.quantity
                cursor.execute(
                    "UPDATE productos SET stock = stock + %s WHERE productoID = %s",
                    (devolver, order_detail.productID),
                )
            sql = """
                UPDATE order_details
                    SET quantity = %s
                WHERE orderID = %s AND productoID = %s
            """
            cursor.execute(sql, (order_detail.quantity, order_detail.orderID, order_detail.productID))
            conteo = cursor.rowcount
            self.db.connection.commit()
            return conteo
        except Exception:
            self.db.connection.rollback()
            raise
        finally:
            cursor.close()

    #4
    def show(self, order_id: int | str = 0, product_id: int | str = 0) -> OrderDetail | None:
        sql = f"""SELECT {COLUMNS} FROM order_details WHERE orderID = %s AND productoID = %s"""
        self.db._asegurar_conexion()
        cursor = self.db.connection.cursor(dictionary=True)
        try:
            cursor.execute(sql, (int(order_id), int(product_id)))
            row = cursor.fetchone()
        finally:
            cursor.close()
        if row is None:
            return None
        return self._to_order_detail(row)

    #5
    def list_all(self) -> list[OrderDetail]:
        sql = f"SELECT {COLUMNS} FROM order_details ORDER BY orderID, productoID"
        rows = self.db.execute_select(sql)
        return [self._to_order_detail(row) for row in rows]

    # Subtotal de cada renglon en SQL (cantidad * precio), ya en DECIMAL.
    def lineas_de_orden(self, order_id: int | str) -> list[dict]:
        sql = """
            SELECT d.orderID, d.productoID AS productID, p.descripcion,
                   d.quantity, d.price,
                   CAST(d.quantity * d.price AS DECIMAL(12,2)) AS subtotal
            FROM order_details d
            INNER JOIN productos p ON p.productoID = d.productoID
            WHERE d.orderID = %s
            ORDER BY d.productoID
        """
        return self.db.execute_select(sql, (int(order_id),))

    @staticmethod
    def _to_order_detail(row: dict) -> OrderDetail:
        return OrderDetail(
            orderID=row["orderID"],
            productID=row["productID"],
            price=row["price"],
            quantity=row["quantity"],
        )


def main() -> None:
    db = None
    try:
        db = Database(get_db_config())
        repository = OrderDetailRepository(db)
        print(repository.list_all())
    finally:
        if db is not None:
            db.close()


if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()
    print("\n. . . H e c h o")
