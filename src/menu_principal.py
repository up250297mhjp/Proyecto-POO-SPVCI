import os, sys
from pathlib import Path
import mysql.connector

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.views.main_view import MainView
from src.menu_product import menuProduct
from src.menu_employee import menuEmployee
from src.menu_order import menuOrder, controlador_orden
from src.menu_order_detail import menuOrderDetail


def menu_principal() -> None:
    view = MainView()
    while True:
        try:
            option = view.ask_option()
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada cancelada. Saliendo del sistema...")
            break
        try:
            if option == "1":
                menuProduct()
            elif option == "2":
                menuEmployee()
            elif option == "3":
                menuOrder()
            elif option == "4":
                menuOrderDetail()
            elif option == "5":
                controlador_orden().list_all()
            elif option == "6":
                controlador_orden().list_with_sale()
            elif option == "7":
                controlador_orden().detail_with_total()
            elif option == "8":
                controlador_orden().greater_than()
            elif option == "0":
                print("\nSaliendo del sistema...")
                break
            else:
                view.show_error("Opción no válida")
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada cancelada.")
        except mysql.connector.IntegrityError:
            view.show_error("No se puede: el registro está relacionado con otros.")
        except mysql.connector.Error as error:
            view.show_error(f"Error de base de datos: {error}")


if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    menu_principal()
    print("\n. . . H e c h o")
