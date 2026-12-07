import os, sys
from pathlib import Path
import mysql.connector

# Add the project root so this file can also be run directly.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.config import get_db_config
from src.repositories.database import Database
from src.controllers.employee_controller import EmployeeController
from src.repositories.employee_repository import EmployeeRepository
from src.views.employee_view import EmployeeView


def menuEmployee() -> None:
    db = Database(get_db_config())
    repository = EmployeeRepository(db)
    view = EmployeeView()
    controller = EmployeeController(repository, view)
    
    '''
    # Alta
    employeeModel = view.insert()
    controller.insert(employeeModel)
    '''
    # controller.insertar()

    # controller.delete()
    # controller.show()
    # controller.update()
    # controller.pdContratados()

    while True:
        try:
            option = view.menu()
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada cancelada. Saliendo del menú...")
            break
        try:
            if option == "1":   # Altas
                controller.insert()
            elif option == "2": # Bajas
                controller.delete()
            elif option == "3": # Cambios
                controller.update()
            elif option == "4": # Consultas
                controller.show()
            elif option == "5": # Listado
                controller.list_all()
            elif option == "6": # Query
                controller.pdContratados()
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
    menuEmployee()
    print("\n. . . H e c h o")
