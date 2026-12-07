import os
from decimal import Decimal, InvalidOperation


class OrderDetail:

    def __init__(self, orderID: int, productID: int, price: Decimal, quantity: int):
        try:
            self.orderID = int(orderID)
            self.productID = int(productID)
            self.quantity = int(quantity)
        except (TypeError, ValueError) as exc:
            raise ValueError("La orden, el producto y la cantidad deben ser números enteros") from exc
        try:
            self.price = Decimal(str(price))
        except InvalidOperation as exc:
            raise ValueError("El precio debe ser un número válido") from exc
        if self.orderID < 1 or self.productID < 1:
            raise ValueError("La orden y el producto deben ser mayores a cero")
        if self.quantity < 1 or self.quantity > 32767:
            raise ValueError("La cantidad debe estar entre 1 y 32767")
        if self.price < 0:
            raise ValueError("El precio no puede ser negativo")

    def __str__(self) -> str:
        return (
            f"Orden: {self.orderID} | "
            f"Producto: {self.productID} | "
            f"Cantidad: {self.quantity} | "
            f"Precio: {self.price}"
        )


def _to_order_detail(row: dict) -> OrderDetail:
    return OrderDetail(
        orderID=row["orderID"],
        productID=row["productID"],
        price=row["price"],
        quantity=row["quantity"],
    )


def main() -> None:
    a2 = OrderDetail(2, 1, Decimal("20.00"), 5)
    print(a2)

    a3 = OrderDetail(1, 2, Decimal("15.00"), 3)
    print(a3)

    print(a3 == a2)  # False


if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()
    print("\n. . . H e c h o")
