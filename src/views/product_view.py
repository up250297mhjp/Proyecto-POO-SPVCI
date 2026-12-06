import os, sys
from pathlib import Path
from datetime import datetime
from decimal import Decimal, InvalidOperation

# Add the project root so this file can also be run directly.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.models.product import Product
from src.views.base_view import BaseView

class ProductView(BaseView):

    #@staticmethod
    def menuProduct(self) -> str:
        print('''
======= Menu de Productos =============
1. Altas
2. Bajas
3. Cambios
4. Consultas
5. Listado
6. Query con búsqueda
0. Regresar
======================================='''
        )
        return input("Seleccione una opción: ").strip()

    #1
    def insert(self) -> dict: #1     Employee | dict
        print("\n==============Alta de producto==============")
        description =  input("Ingrese la descripción del producto: ")
        try:
            price = Decimal(input("Ingrese el precio del producto    :$ ").strip())
        except InvalidOperation:
            raise ValueError("El precio debe ser un número válido")
        try:
            stock = int(input("Ingrese el stock del producto        :"))
        except ValueError:
            raise ValueError("El stock debe ser un número entero")
        if stock < 0:
            raise ValueError("El stock no puede ser negativo")
        producto = Product(description, price, stock, 0)
        return producto
        #return {"employeeID": 0, "last_name":last_name, "first_name":first_name, "birth_date":birth_date, "hire_date":hire_date}  # dict
    #3
    '''def update(self, product:Product) -> Product:
        print("Dejar en blanco para no cambiar")
        print(f"Modificar producto con ID: {product.productID}")

        new_description = input(f"Descripción {product.description}: ").strip()
        new_price = input(f"Precio   {product.price}: ").strip()
        new_stock = input(f"Stock   {product.stock}: ").strip()

        description = new_description or product.description
        price = new_price or product.price

        try:
            pass
        except ValueError as error:
            raise ValueError("Las fechas deben tener el formato YYYY-MM-DD") from error

        return Product(
            product.product_id,
            description,
            price,
            stock,
        )'''

    #3
    def actualizar(self, current: Product ) -> dict:
        print("Actualizar producto: ", current.product_id)

        print(f"Descripción: {current.description}")
        new_descrption = input("Ingrese la nueva descripción (dejar en blanco para no cambiar): ") 
        if new_descrption == "":
            new_descrption = current.description

        print(f"\nPrecio actual: {current.price}")
        new_price = input("Ingrese el nuevo precio (dejar en blanco para no cambiar): ")
        if new_price == "":
            new_price = current.price

        print(f"\nStock actual: {current.stock}")
        new_stock = input("Ingrese el nuevo stock (dejar en blanco para no cambiar): ")
        if new_stock == "":
            new_stock = int(current.stock)


        return {
            "description": new_descrption,
            "price": new_price,
            "stock": new_stock,
        }

    #4
    def show(self, product: Product) -> None:
        print(f'''===========Mostrar Producto=============
ID         : {product.product_id}
Descripción: {product.description}
Precio     : {self.format_money(product.price)}
Stock      : {product.stock}    
         ''')

    #5
    def list_all(self, products: list[Product]) -> None:
        if products:
            idt = "ID"
            desc = "Descripción"
            pre = "Precio"
            stk = "Stock"
            print("\n====================Listado de Productos=====================")
            print(f'''{idt:>3} | {desc:<40} | {pre:<5}| {stk:>5} ''')
            for pro in products:
                print(
                    f"{pro.product_id:>3} | {pro.description:<40} | {self.format_money(pro.price):>8} | {pro.stock:>5}"
                )
            print("==============================================================")
                #print(f"El sueldo es: {sueldo:^15,.2f}")
        else:
            print("No existen productos")

        
def main():
    #EmployeeView.menuEmployee()
    view = ProductView()
    view.menuProduct()
    
    product1 = Product(9, "Coca cola 600 ml", 34, 5)
    #product2 = Product(10, "Pitt", "Brad", "2010-01-02")
    #EmployeeView.show(employee1)
    view.showProduct(product1)

    lista = [product1]
    #EmployeeView.list_all(lista)
    #view.list_all(lista)

    #employee = EmployeeView.insert()
    #print(employee)

    #employee_update = EmployeeView.update(employee2)
    #print(employee_update)
    

if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()
    print("\n. . . H e c h o")
