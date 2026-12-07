import os, sys
from pathlib import Path
from datetime import date, datetime
from decimal import Decimal, InvalidOperation

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.models.order import Order
from src.views.base_view import BaseView


class OrderView(BaseView):

    def menu(self) -> str:
        print('''
======= Menu de Ordenes ==============
1. Altas
2. Bajas
3. Cambios
4. Consultas
5. Listado
0. Regresar
======================================='''
        )
        return input("Seleccione una opción: ").strip()

    def pedir_id(self) -> str:
        return input("\nIngrese el ID: ")

    def confirmar_baja(self) -> bool:
        opcion = input("¿Deseas Eliminarlo? (s/n): ").strip().lower()
        return opcion == "s" or opcion == "si"

    def pedir_monto(self) -> Decimal:
        texto = input("Mostrar órdenes con venta mayor a: ").strip().replace(",", ".")
        if texto.startswith("-"):
            raise ValueError("El monto no puede ser negativo.")
        try:
            monto = Decimal(texto)
        except InvalidOperation:
            raise ValueError("El monto no es válido. Ejemplo: 300 o 300.50")
        # DECIMAL(12,2) es el tope de la venta. 1e400 cabe en Decimal, no en esa columna.
        if (not monto.is_finite()) or monto > Decimal("9999999999.99"):
            raise ValueError("El monto debe ser un número finito. Ejemplo: 300 o 300.50")
        return monto

    def _leer_fecha(self, texto: str) -> date:
        partes = texto.split("-")
        if len(partes) != 3 or len(partes[0]) != 4 or len(partes[1]) != 2 or len(partes[2]) != 2:
            raise ValueError("La fecha debe tener el formato YYYY-MM-DD")
        if not (partes[0].isdigit() and partes[1].isdigit() and partes[2].isdigit()):
            raise ValueError("La fecha debe tener el formato YYYY-MM-DD")
        anio = int(partes[0])
        if anio < 2000 or anio > 2100:
            raise ValueError("El año debe estar entre 2000 y 2100")
        try:
            return datetime.strptime(texto, "%Y-%m-%d").date()
        except ValueError as error:
            raise ValueError("La fecha debe tener el formato YYYY-MM-DD") from error

    #1
    def insert(self) -> Order:
        print("\n==============Alta de orden==============")
        try:
            employee_id = int(input("ID del empleado que atendió la orden: ").strip())
        except ValueError:
            raise ValueError("El ID del empleado debe ser un número entero")
        if employee_id < 1:
            raise ValueError("El ID del empleado debe ser mayor a cero")
        texto = input("Fecha (YYYY-MM-DD). Enter para hoy: ").strip()
        if texto == "":
            order_date = date.today()
        else:
            order_date = self._leer_fecha(texto)
        return Order(employee_id, order_date)

    #3
    def actualizar(self, current: Order) -> Order:
        print("Actualizar orden: ", current.orderID)
        print(f"Empleado actual: {current.employeeID} {current.employee_name}")
        new_emp = input("Nuevo ID de empleado (Enter no cambia): ").strip()
        if new_emp == "":
            employee_id = current.employeeID
        else:
            try:
                employee_id = int(new_emp)
            except ValueError:
                raise ValueError("El ID del empleado debe ser un número entero")
            if employee_id < 1:
                raise ValueError("El ID del empleado debe ser mayor a cero")

        print(f"Fecha actual: {current.order_date}")
        new_fecha = input("Nueva fecha YYYY-MM-DD (Enter no cambia): ").strip()
        if new_fecha == "":
            order_date = current.order_date
        else:
            order_date = self._leer_fecha(new_fecha)
        return Order(employee_id, order_date, current.orderID, current.employee_name)

    #4
    def show(self, order: Order) -> None:
        print(f'''===========Mostrar Orden=============
ID       : {order.orderID}
Fecha    : {order.order_date}
Empleado : {order.employee_name} (ID {order.employeeID})
Para ver los productos y la venta total, use la opción 7 del menú principal.
         ''')

    #5
    def list_all(self, orders: list[Order]) -> None:
        print("\n------- LISTA DE ÓRDENES -------")
        if not orders:
            print("No hay órdenes registradas.")
            return
        print(f"{'Orden':<8} | {'Fecha':<12} | {'Empleado':<24}")
        print("-" * 50)
        for order in orders:
            print(f"{order.orderID:<8} | {str(order.order_date):<12} | {order.employee_name:<24}")

    def list_with_sale(self, filas: list[dict], texto_vacio: str) -> None:
        print("\n------- ÓRDENES CON SU VENTA -------")
        if not filas:
            print(texto_vacio)
            return
        print(f"{'Orden':<8} | {'Fecha':<12} | {'Empleado':<24} | {'Venta $':>12}")
        print("-" * 64)
        for fila in filas:
            print(
                f"{fila['orderID']:<8} | {str(fila['order_date']):<12} | "
                f"{fila['employee_name']:<24} | {self.format_money(fila['venta']):>12}"
            )

    def show_detail_total(self, order: Order, lineas: list[dict], venta) -> None:
        print(f'''===========Detalle con venta total=============
ID       : {order.orderID}
Fecha    : {order.order_date}
Empleado : {order.employee_name} (ID {order.employeeID})
         ''')
        print("------- DETALLE DE LA ORDEN -------")
        if not lineas:
            print("Esta orden no tiene productos.")
        else:
            print(f"{'Producto':<34} | {'Cant.':>6} | {'Precio':>10} | {'Subtotal':>10}")
            print("-" * 70)
            for fila in lineas:
                print(
                    f"{fila['descripcion']:<34} | {fila['quantity']:>6} | "
                    f"{self.format_money(fila['price']):>10} | {self.format_money(fila['subtotal']):>10}"
                )
        print("-" * 70)
        print("VENTA TOTAL: $" + self.format_money(venta))


def main():
    view = OrderView()
    view.menu()


if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()
    print("\n. . . H e c h o")
