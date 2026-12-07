import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.config import get_db_config
from src.repositories.database import Database
from src.models.order import Order
from src.repositories.order_repository import OrderRepository
from src.repositories.order_detail_repository import OrderDetailRepository
from src.repositories.employee_repository import EmployeeRepository
from src.views.order_view import OrderView
from src.controllers.base_controller import BaseController


class OrderController(BaseController):
    def __init__(self, repository: OrderRepository, view: OrderView) -> None:
        self.repository = repository
        self.view = view
        self.details = OrderDetailRepository(repository.db)
        self.employees = EmployeeRepository(repository.db)
        self.actions = {
            "1": self.insert,
            "2": self.delete,
            "3": self.actualizar,
            "4": self.show,
            "5": self.list_all,
        }

    def insert(self) -> None: #1
        try:
            order = self.view.insert()
            if not isinstance(order, Order):
                order = Order(**order)
        except ValueError as error:
            self.view.show_error(str(error))
            return
        if self.employees.show(order.employeeID) is None:
            self.view.show_error("No existe el empleado indicado.")
            return
        new_id = self.repository.insert(order)
        self.view.show_message(f"\nOrden con ID {new_id}: registrada correctamente")

    def delete(self) -> None: #2
        order = self._find_order()
        if not order:
            return
        cuantos = self.repository.contar_detalles(order.orderID)
        if cuantos > 0:
            self.view.show_message(
                "Esta orden tiene " + str(cuantos) + " detalle(s). "
                "La llave foránea está en ON DELETE RESTRICT."
            )
            self.view.show_message(
                "MySQL no deja borrar la orden mientras sigan sus renglones."
            )
            self.view.show_message(
                "Primero se borran los detalles y después la orden. El stock se regresa."
            )
        else:
            self.view.show_message("La orden no tiene detalles. Se borrará solo el encabezado.")
        if self.view.confirmar_baja():
            conteo = self.repository.delete(order.orderID)
            if conteo == 0:
                self.view.show_error("No se eliminó la orden")
                return
            if cuantos > 0:
                self.view.show_message(
                    "Se borraron los detalles y después la orden " + str(order.orderID)
                )
            else:
                self.view.show_message(f"Orden ID: {order.orderID} eliminada")

    def actualizar(self) -> None: #3
        order = self._find_order()
        if order is None:
            return
        self.view.show(order)
        try:
            updated = self.view.actualizar(order)
            if not isinstance(updated, Order):
                updated = Order(**updated)
        except ValueError as error:
            self.view.show_error(str(error))
            return
        if self.employees.show(updated.employeeID) is None:
            self.view.show_error("No existe el empleado indicado.")
            return
        self.repository.update(updated)
        self.view.show_message(f"Orden ID: {updated.orderID} modificada")

    def show(self) -> None: #4
        order = self._find_order()
        if order:
            self.view.show(order)

    def list_all(self) -> None: #5
        lista = self.repository.list_all()
        self.view.list_all(lista)

    def list_with_sale(self) -> None:
        filas = self.repository.list_with_sale()
        self.view.list_with_sale(filas, "No hay órdenes registradas.")

    def detail_with_total(self) -> None:
        order = self._find_order()
        if order is None:
            return
        lineas = self.details.lineas_de_orden(order.orderID)
        venta = self.repository.sale_total(order.orderID)
        self.view.show_detail_total(order, lineas, venta)

    def greater_than(self) -> None:
        try:
            monto = self.view.pedir_monto()
        except ValueError as error:
            self.view.show_error(str(error))
            return
        filas = self.repository.list_greater_than(monto)
        self.view.list_with_sale(filas, "No hay órdenes con venta mayor a ese monto.")

    def _find_order(self) -> Order | None:
        id = self.view.pedir_id()
        try:
            int(id)
        except ValueError:
            self.view.show_error("El ID debe ser un número entero")
            return None
        order = self.repository.show(id)
        if order is None:
            self.view.show_error(f"La orden {id} no existe")
        return order


def main():
    db = Database(get_db_config())
    repository = OrderRepository(db)
    view = OrderView()
    controller = OrderController(repository, view)
    controller.list_all()

if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()
    print("\n. . . H e c h o")
