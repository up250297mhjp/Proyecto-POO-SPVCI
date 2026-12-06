import os, sys
import pandas as pd

from pathlib import Path
# Add the project root so this file can also be run directly.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.models.product import Product
from src.config import get_db_config
from src.repositories.database import Database

# La tabla del proyecto POO es productos(productoID, descripcion, precio, stock).
# Los alias dejan los nombres que ya usa la clase Product.
COLUMNS = "productoID AS productID, descripcion AS description, precio AS price, stock"

class ProductRepository:
    def __init__(self, database: Database) -> None:
        self.db = database

    #1
    def insert(self, product: Product) -> int:
        sql = """
            INSERT INTO productos (descripcion, precio, stock) 
            VALUES (%s, %s, %s)
        """
        _, new_id = self.db.execute_abc(sql, (product.description, product.price, product.stock))
        return new_id
    
    #2
    def delete(self, id: int | str) -> int:
        sql = "DELETE FROM productos WHERE productoID = %s"
        conteo, _ = self.db.execute_abc(sql, (int(id),))
        return conteo

    #3
    '''def update(self, product: Product) -> int:
        sql = """
            UPDATE productos
               SET descripcion = %s, precio = %s, stock = %s
            WHERE productoID = %s
        """
        parametros = (product.description, product.price, product.stock, product.product_id,)
        conteo, _ = self.db.execute_abc(sql, (parametros))        
        return conteo
    '''
   
    #3 largo
    def actualizar(self, product: Product) -> int:
        sql = """
            UPDATE productos
                SET descripcion = %s, precio = %s, stock = %s
            WHERE productoID = %s
        """
        parametros = (product.description, product.price, product.stock, product.product_id,)
        self.db._asegurar_conexion()
        cursor = self.db.connection.cursor()
        try:
            cursor.execute(sql, parametros) 
            self.db.connection.commit()
            return cursor.rowcount
        except Exception:
            self.db.connection.rollback()
            raise
        finally:
            cursor.close()

    #4 mostrar
    '''
    def show(self, id: int | str = 0) -> Product | None:
        sql = f"""SELECT {COLUMNS} FROM productos WHERE productoID = %s """
        rows = self.db.execute_select(sql, (id,))
        return self._to_pro(rows[0]) if rows else None   # No importa el orden de los atributos 
    '''

    #4 largo 
    def show(self, id: int | str = 0) -> Product | None:
        sql = f"""SELECT {COLUMNS} FROM productos WHERE productoID = %s """
        self.db._asegurar_conexion()
        cursor = self.db.connection.cursor(dictionary=True)
        try:
            cursor.execute(sql, (int(id),))
            row = cursor.fetchone()    # si son varios fetchall()
        finally:
            cursor.close()
        if row is None:
            return None
        #return self._to_employee(row) # No importa el orden 
        return Product(
            row["description"],
            row["price"],
            row["stock"],
            row["productID"],
        ) # El orden en base al Model

    #5
    def list_all(self) -> list[Product]:   #! funciona con la validacion
        sql = f"SELECT {COLUMNS} FROM productos"
        #sql = f"SELECT {COLUMNS} FROM employees where year(hire_date) = %s"
        rows = self.db.execute_select(sql)
        #rows = self.db.execute_select(sql, (1992,))
        return [self._to_product(row) for row in rows]        

    #6
    def pdbuscar(self, busqueda: int | str) -> pd.DataFrame:
        sql = f"""
SELECT {COLUMNS}
FROM productos
WHERE descripcion LIKE %s
        """
        patron = f"%{busqueda}%"
        rows = self.db.execute_select(sql,(patron,))
        return pd.DataFrame(rows)


    @staticmethod
    def _to_product(row: dict) -> Product:
        return Product(        # No importa el orden de los atributos
            product_id=row["productID"],
            description=row["description"],
            price=row["price"],
            stock=row["stock"],
        )


def main() -> None:
    db = None
    try:
        db = Database(get_db_config())
        repository = ProductRepository(db)

        product = repository.show(9)            
        print(product)

        '''
        print()
        lista = repository.list_all()
        print(" ID  Last_Name    first_name     Fecha_Nac    Fecha_Contratacion")
        for emp in lista:
            print(f"{emp.employeeID:>3} {emp.last_name:<20}")
        ''' 
        
        print()
        df = repository.pdbuscar('Queso')
        print(df)

    finally:
        if db is not None:
            db.close()


if __name__ == "__main__":
    os.system("cls")
    main()
    print("\n. . . H e c h o")
