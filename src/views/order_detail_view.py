import os, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.models.order_detail import OrderDetail
from src.views.base_view import BaseView


class OrderDetailView(BaseView):

    def menu(self) -> str:
        print('''
======= Menu de Detalle de Ordenes =====
1. Altas
2. Bajas
3. Cambios
4. Consultas
5. Listado
0. Regresar
========================================='''
        )
        return input("Seleccione una opción: ").strip()

    def confirmar_baja(self) -> bool:
        opcion = input("¿Deseas Eliminarlo? (s/n): ").strip().lower()
        return opcion == "s" or opcion == "si"

    def pedir_ids_detalle(self) -> tuple[int, int]:
        try:
            order_id = int(input("\nID de la orden: ").strip())
            product_id = int(input("ID del producto: ").strip())
        except ValueError:
            raise ValueError("La orden y el producto deben ser números enteros")
        return order_id, product_id

    def _leer_cantidad(self, prompt: str) -> int:
        try:
            quantity = int(input(prompt).strip())
        except ValueError:
            raise ValueError("La cantidad debe ser un número entero")
        if quantity < 1 or quantity > 32767:
            raise ValueError("La cantidad debe estar entre 1 y 32767")
        return quantity

    def _pedir_ids(self) -> tuple[int, int]:
        try:
            order_id = int(input("ID de la orden: ").strip())
            product_id = int(input("ID del producto: ").strip())
        except ValueError:
            raise ValueError("La orden y el producto deben ser números enteros")
        if order_id < 1 or product_id < 1:
            raise ValueError("La orden y el producto deben ser mayores a cero")
        return order_id, product_id

    #1
    def insert(self) -> dict:
        print("\n==============Alta de detalle==============")
        order_id, product_id = self._pedir_ids()
        quantity = self._leer_cantidad("Cantidad: ")
        return {"orderID": order_id, "productID": product_id, "quantity": quantity}

    #3
    def pedir_cantidad(self) -> int:
        return self._leer_cantidad("Nueva cantidad: ")

    #4
    def show(self, detail: OrderDetail) -> None:
        print(f'''===========Mostrar Detalle=============
Orden     : {detail.orderID}
Producto  : {detail.productID}
Cantidad  : {detail.quantity}
Precio    : {self.format_money(detail.price)}
Subtotal  : {self.format_money(detail.quantity * detail.price)}
         ''')

    #5
    def list_all(self, details: list[OrderDetail]) -> None:
        print("\n------- DETALLES -------")
        if not details:
            print("No hay detalles registrados.")
            return
        print(f"{'Orden':<8} | {'Producto':<10} | {'Cant.':>6} | {'Precio':>10}")
        print("-" * 46)
        for detail in details:
            print(
                f"{detail.orderID:<8} | {detail.productID:<10} | {detail.quantity:>6} | "
                f"{self.format_money(detail.price):>10}"
            )


def main():
    view = OrderDetailView()
    view.menu()


if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()
    print("\n. . . H e c h o")
