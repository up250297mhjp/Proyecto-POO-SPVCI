import os
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation


@dataclass
class OrderDetail:
    orderID: int
    productID: int
    price: Decimal
    quantity: int

    def __post_init__(self) -> None:
        try:
            self.orderID = int(self.orderID)
            self.productID = int(self.productID)
            self.quantity = int(self.quantity)
        except (TypeError, ValueError) as exc:
            raise ValueError("La orden, el producto y la cantidad deben ser números enteros") from exc
        try:
            self.price = Decimal(str(self.price))
        except InvalidOperation as exc:
            raise ValueError("El precio debe ser un número válido") from exc
        if self.orderID < 1 or self.productID < 1:
            raise ValueError("La orden y el producto deben ser mayores a cero")
        if self.quantity < 1:
            raise ValueError("La cantidad debe ser mayor a cero")
        if self.price < 0:
            raise ValueError("El precio no puede ser negativo")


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
    print(a2 == a2)  # True


if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()
    print("\n. . . H e c h o")
