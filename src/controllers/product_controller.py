import os
import sys
from dataclasses import replace

#'''
from pathlib import Path
# Add the project root so this file can also be run directly.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.config import get_db_config
from src.repositories.database import Database
#'''

from src.models.product import Product
from src.repositories.product_repository import ProductRepository
from src.views.product_view import ProductView
from src.controllers.base_controller import BaseController

#class EmployeeController:
class ProductController(BaseController):
    def __init__(self, repository: ProductRepository, view: ProductView) -> None:
        #super().__init__(repository, view)
        self.repository = repository
        self.view = view
        #'''
        self.actions = {
            "1": self.insert,
            "2": self.delete,
            "3": self.actualizar,
            "4": self.show,
            "5": self.list_all,
            "6": self.pdbuscar,
        }
        #'''

    def insert(self) -> None: #1
        try:
            product = self.view.insert()
            if not isinstance(product, Product):
                product = Product(**product)
        except ValueError as error:  # el modelo rechazó los datos
            self.view.show_error(str(error))
            return        
        new_id = self.repository.insert(product)
        self.view.show_message(f"\nProducto con ID {new_id}: registrado correctamente")

    def delete(self) -> None: #2
        product = self._find_product()
        if product:
            opcion = input("¿Deseas Eliminarlo? (s/n): ").strip().lower()
            if opcion == "s" or opcion == "si": 
                conteo = self.repository.delete(product.product_id)        
                self.view.show_message(f"Producto ID: {product.product_id} eliminado")

    def update(self) -> None: #3
        product = self._find_product()
        if product:
            self.view.show(product)
            updated_product = self.view.actualizar(product)
            print("-->", updated_product)
            conteo = self.repository.actualizar(updated_product)
            self.view.show_message(f"Producto ID: {updated_product.product_id} Modificado")
        else:
            return

    def actualizar(self) -> None: #3
        # cadena.replace(viejo, nuevo)        
        product = self._find_product()
        if product is None:
            return
        self.view.show(product)
        try:
            updated = replace(product, **self.view.actualizar(product))   # @dataclass (Models) 
        except ValueError as error:
            self.view.show_error(error)
            return            
        conteo = self.repository.actualizar(updated)
        self.view.show_message(f"Producto ID: {updated.product_id} Modificado")


    def show(self) -> None: #4
        product = self._find_product()
        if product:
            self.view.show(product)


    def list_all(self) -> None: #5
        lista = self.repository.list_all()        
        self.view.list_all(lista)

    def pdbuscar(self) -> None: #6
        self.view.show_message("\n=============Búsqueda de productos==============")
        busqueda = input("Ingrese la descripción del producto: ")
        df = self.repository.pdbuscar(busqueda)
        print(f"Mostrando productos con \"{busqueda}\"\n")
        print(df)

    def _find_product(self) -> Product | None:
        """Pide un ID y busca al producto. Si no existe, avisa y devuelve None."""
        id = input("\nIngrese el ID: ")
        try:
            int(id)
        except ValueError:
            self.view.show_error("El ID debe ser un número entero")
            return None
        product = self.repository.show(id)
        if product is None:
            self.view.show_error(f"El producto {id} no existe")
        return product


#'''        
def main():
    db = Database(get_db_config())
    repository = ProductRepository(db)
    view = ProductView()
    controller = ProductController(repository, view)

    #controller.show()
    controller.list_all()
    #controller.pdContratados()

if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()
    print("\n. . . H e c h o")

#'''
