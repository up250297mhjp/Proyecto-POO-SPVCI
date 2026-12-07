import os, sys
from pathlib import Path

# Add the project root so this file can also be run directly.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.views.base_view import BaseView

class MainView(BaseView):
    def ask_option(self) -> str:
        print("""
========== Sistema "Punto de Venta" ==========
1. Productos
2. Empleados
3. Ordenes: altas, bajas, cambios y consultas
4. Detalle de ordenes: altas, bajas, cambios y consultas
5. Lista de las ordenes
6. Lista de las ordenes con su venta
7. Detalle de una orden con su venta total
8. Ordenes mayores a cierta venta
0. Salir
==============================================""")
        return input("Seleccione una opción: ").strip()

def main():
    MainView().ask_option()

if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()
    print("\n. . . H e c h o")
