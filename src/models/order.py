import os
from dataclasses import dataclass
from datetime import date


@dataclass
class Order:
    employeeID: int
    order_date: date
    # orderID, igual que OrderDetail y la columna de la tabla orders.
    orderID: int | None = None
    employee_name: str = ""

    def __post_init__(self) -> None:
        try:
            self.employeeID = int(self.employeeID)
        except (TypeError, ValueError) as exc:
            raise ValueError("El empleado debe ser un número entero") from exc
        if self.employeeID < 1:
            raise ValueError("El empleado debe ser mayor a cero")

        if isinstance(self.order_date, str):
            try:
                self.order_date = date.fromisoformat(self.order_date)
            except ValueError as exc:
                raise ValueError("La fecha debe tener el formato YYYY-MM-DD") from exc

        if self.orderID is not None:
            try:
                self.orderID = int(self.orderID)
            except (TypeError, ValueError) as exc:
                raise ValueError("La orden debe ser un número entero") from exc


def _to_order(row: dict) -> Order:
    return Order(
        orderID=row["orderID"],
        employeeID=row["employeeID"],
        order_date=row["order_date"],
        employee_name=row.get("employee_name", ""),
    )


def main() -> None:
    a2 = Order(2, date.today(), 1)
    print(a2)
    print(type(a2))

    a3 = Order(1, date.today(), 2, "Ana López")
    print(a3)

    print(a2 == a3)  # False


if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()
    print("\n. . . H e c h o")
