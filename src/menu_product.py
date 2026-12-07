import os, sys
from pathlib import Path
import mysql.connector

# Add the project root so this file can also be run directly.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.config import get_db_config
from src.repositories.database import Database
from src.controllers.product_controller import ProductController
from src.repositories.product_repository import ProductRepository
from src.views.product_view import ProductView


def menuProduct() -> None:
    db = Database(get_db_config())
    repository = ProductRepository(db)
    view = ProductView()
    controller = ProductController(repository, view)

    while True:
        try:
            option = view.menuProduct()
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada cancelada. Saliendo del menú...")
            break
        try:
            if option == "1":   # Altas
                controller.insert()
            elif option == "2": # Bajas
                controller.delete()
            elif option == "3": # Cambios
                controller.actualizar()
            elif option == "4": # Consultas
                controller.show()
            elif option == "5": # Listado
                controller.list_all()
            elif option == "6": # Query
                controller.pdbuscar()
            elif option == "0":
                print("Saliendo del menú...")
                break
            else:
                print("Opción no válida. Intente nuevamente.")
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada cancelada.")
        except mysql.connector.IntegrityError:
            view.show_error("No se puede: el registro está relacionado con otros (por ejemplo, tiene órdenes).")
        except mysql.connector.Error as error:
            view.show_error(f"Error de base de datos: {error}")


if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    menuProduct()
    print("\n. . . H e c h o")
