from datetime import date
from decimal import Decimal, InvalidOperation


class BaseView:
    """Funciones de consola que comparten todas las vistas (pedir datos y mostrar mensajes)."""

    def show_message(self, message) -> None:
        print(message)

    def show_error(self, message) -> None:
        print("***", message, "***")

    def format_money(self, value) -> str:
        # En pantalla el dinero se ve con 2 decimales. En MySQL sigue siendo DECIMAL.
        if value is None:
            return "0.00"
        return f"{Decimal(str(value)):.2f}"

    