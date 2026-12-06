import os
import sys
import mysql.connector
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.config import get_db_config
from src.repositories.database import Database
from src.models.order_detail import OrderDetail
from src.repositories.order_detail_repository import OrderDetailRepository
from src.repositories.order_repository import OrderRepository
from src.repositories.product_repository import ProductRepository
from src.views.order_detail_view import OrderDetailView
from src.controllers.base_controller import BaseController


class OrderDetailController(BaseController):
    def __init__(self, repository: OrderDetailRepository, view: OrderDetailView) -> None:
        self.repository = repository
        self.view = view
        self.orders = OrderRepository(repository.db)
        self.products = ProductRepository(repository.db)
        self.actions = {
            "1": self.insert,
            "2": self.delete,
            "3": self.actualizar,
            "4": self.show,
            "5": self.list_all,
        }

    def insert(self) -> None: #1
        try:
            datos = self.view.insert()
        except ValueError as error:
            self.view.show_error(str(error))
            return
        if self.orders.show(datos["orderID"]) is None:
            self.view.show_error(f"La orden {datos['orderID']} no existe")
            return
        product = self.products.show(datos["productID"])
        if product is None:
            self.view.show_error(f"El producto {datos['productID']} no existe")
            return
        try:
            detail = OrderDetail(datos["orderID"], datos["productID"], product.price, datos["quantity"])
            self.repository.insert(detail)
        except ValueError as error:
            self.view.show_error(str(error))
            return
        except mysql.connector.IntegrityError:
            self.view.show_error("Ese producto ya está en la orden.")
            return
        self.view.show_message("\nDetalle registrado. El precio quedó en $" + self.view.format_money(product.price))

    def delete(self) -> None: #2
        detail = self._find_detail()
        if not detail:
            return
        self.view.show(detail)
        opcion = input("¿Deseas Eliminarlo? (s/n): ").strip().lower()
        if opcion == "s" or opcion == "si":
            conteo = self.repository.delete(detail.orderID, detail.productID)
            if conteo == 0:
                self.view.show_error("No se eliminó el detalle")
                return
            self.view.show_message("Detalle eliminado. El stock del producto se regresó.")

    def actualizar(self) -> None: #3
        detail = self._find_detail()
        if detail is None:
            return
        self.view.show(detail)
        try:
            cantidad = self.view.pedir_cantidad()
            nuevo = OrderDetail(detail.orderID, detail.productID, detail.price, cantidad)
            self.repository.update(nuevo, detail.quantity)
        except ValueError as error:
            self.view.show_error(str(error))
            return
        self.view.show_message("Detalle actualizado.")
        self.view.show(nuevo)

    def show(self) -> None: #4
        detail = self._find_detail()
        if detail:
            self.view.show(detail)

    def list_all(self) -> None: #5
        self.view.list_all(self.repository.list_all())

    def _find_detail(self) -> OrderDetail | None:
        try:
            order_id = int(input("\nID de la orden: ").strip())
            product_id = int(input("ID del producto: ").strip())
        except ValueError:
            self.view.show_error("La orden y el producto deben ser números enteros")
            return None
        detail = self.repository.show(order_id, product_id)
        if detail is None:
            self.view.show_error(f"No hay detalle de la orden {order_id} con el producto {product_id}")
        return detail


def main():
    db = Database(get_db_config())
    repository = OrderDetailRepository(db)
    view = OrderDetailView()
    controller = OrderDetailController(repository, view)
    controller.list_all()

if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()
    print("\n. . . H e c h o")
