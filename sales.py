#imports the connect function from database to establish a connection with SQL
from dataBase import connect

class Sales:
    #Records a sale through checking stock, inserting the table, and updating quantity
    @staticmethod
    def record_sale(product_id, quantity):

        conn = connect()
        c = conn.cursor()

        try: 
            c.execute(
                "SELECT quantity, price FROM products WHERE id = ?",
                (product_id,)      
            )
            result = c.fetchone()
            
            if result is None:
                print("Product does not exist.")
                return 
            
            current_stock, current_price = result

            if current_stock < quantity: 
                print("Not enough stock.")
                return 
            
            c.execute(
                "INSERT INTO sales (product_id, quantity_sold, price_at_sale) VALUES (?, ?, ?)",
                (product_id, quantity, current_price)      
            )
            
            c.execute(
                "UPDATE products SET quantity = quantity - ? WHERE id = ?",
                (quantity, product_id)      
            )

            conn.commit() 
            print("Sale recorded successfully.")

        except Exception as e: 
            conn.rollback()
            print(f"Error recording sales: {e}")

        finally:    
            conn.close()

        
