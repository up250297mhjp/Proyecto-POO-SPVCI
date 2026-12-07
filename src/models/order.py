import os
from datetime import date


class Order:

    def __init__(self, employeeID: int, order_date: date, orderID: int | None = None, employee_name: str = ""):
        try:
            self.employeeID = int(employeeID)
        except (TypeError, ValueError) as exc:
            raise ValueError("El empleado debe ser un número entero") from exc
        if self.employeeID < 1:
            raise ValueError("El empleado debe ser mayor a cero")

        if isinstance(order_date, str):
            try:
                order_date = date.fromisoformat(order_date)
            except ValueError as exc:
                raise ValueError("La fecha debe tener el formato YYYY-MM-DD") from exc
        self.order_date = order_date

        if orderID is not None:
            try:
                self.orderID = int(orderID)
            except (TypeError, ValueError) as exc:
                raise ValueError("La orden debe ser un número entero") from exc
        else:
            self.orderID = None
        self.employee_name = employee_name or ""

    def __str__(self) -> str:
        return (
            f"orderID: {self.orderID} | "
            f"Empleado: {self.employee_name} (ID {self.employeeID}) | "
            f"Fecha: {self.order_date}"
        )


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
