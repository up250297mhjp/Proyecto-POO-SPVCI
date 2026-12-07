import os, sys
from pathlib import Path
import mysql.connector

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.config import get_db_config
from src.repositories.database import Database
from src.controllers.order_controller import OrderController
from src.repositories.order_repository import OrderRepository
from src.views.order_view import OrderView


def controlador_orden() -> OrderController:
    db = Database(get_db_config())
    return OrderController(OrderRepository(db), OrderView())


def menuOrder() -> None:
    controller = controlador_orden()
    view = controller.view

    while True:
        try:
            option = view.menu()
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada cancelada. Saliendo del menú...")
            break
        try:
            if option == "1":
                controller.insert()
            elif option == "2":
                controller.delete()
            elif option == "3":
                controller.actualizar()
            elif option == "4":
                controller.show()
            elif option == "5":
                controller.list_all()
            elif option == "0":
                print("Saliendo del menú...")
                break
            else:
                print("Opción no válida. Intente nuevamente.")
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada cancelada.")
        except mysql.connector.IntegrityError:
            view.show_error("No se puede: el registro está relacionado con otros.")
        except mysql.connector.Error as error:
            view.show_error(f"Error de base de datos: {error}")


if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    menuOrder()
    print("\n. . . H e c h o")
