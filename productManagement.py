import sqlite3 
from dataBase import connect

class Product:
    #Creates a product in the products table 
    @staticmethod
    def add_product(name, price, quantity):
        conn = connect()
        c = conn.cursor()
        try: 
            c.execute(
                "INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)",
                (name, price, quantity)
            )
            print(f"Product {name.replace(" ","")} has successfully been created")
            conn.commit()

        except sqlite3.IntegrityError as e:
            print(f"Duplicate product: {e}") 
            conn.rollback()

        finally:
            conn.close()

    #Returns all products in the products table as a list of tuples
    @staticmethod
    def list_products():
        conn = connect()
        c = conn.cursor()
        c.execute("SELECT * FROM products")
        results = c.fetchall()
        conn.close()
        return results
    
    #Updates the quantity of a product's stock to the new quantity specified  
    @staticmethod
    def update_stock(product_id, new_quantity):
        conn = connect()
        c = conn.cursor()
        c.execute(
            "UPDATE products SET quantity = ? WHERE id = ?",
            (new_quantity, product_id)
            )
        conn.commit()
        conn.close()

    #Updates the price of a product to the new price specified 
    @staticmethod
    def update_price(product_id, new_price):
        conn = connect()
        c = conn.cursor()
        c.execute(
            "UPDATE products SET price = ? WHERE id = ?",
            (new_price, product_id)
        )
        conn.commit()
        conn.close()
    
    #Deletes a product using the ID associated 
    @staticmethod 
    def delete_product(product_id):
        conn = connect()
        c = conn.cursor()
        
        c.execute(
            "DELETE FROM products WHERE id = ?",
            (product_id,)
            )
        
        if c.rowcount == 0: 
            print(f"Product id {product_id} does not exist")
        else:
            print(f"Product id {product_id} has been deleted")
        
        conn.commit()
        conn.close()

