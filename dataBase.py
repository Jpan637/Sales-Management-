import sqlite3

DB_Name = "Inventory.db"

#Opens a connection to a SQLite database 
def connect():
    return sqlite3.connect(DB_Name)

def create_tables():
    #Connects to database 
    conn = connect()

    #Creates a cursor to run SQL commands 
    c = conn.cursor()

    #Creates a products table based off the parameters listed
    c.execute('''CREATE TABLE IF NOT EXISTS products(
          id INTEGER PRIMARY KEY, 
          name TEXT NOT NULL UNIQUE,
          price REAL NOT NULL, 
          quantity INTEGER NOT NULL,
          created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
          )
          ''')
    
    #Creates a sales table based off the parameters listed 
    c.execute('''CREATE TABLE IF NOT EXISTS sales(
          id INTEGER PRIMARY KEY, 
          product_id INTEGER NOT NULL,
          quantity_sold INTEGER NOT NULL, 
          price_at_sale REAL NOT NULL, 
          sale_stamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
          FOREIGN KEY (product_id) REFERENCES products(id)
          )
          ''')
    
    #saves the changes and closes the connection
    conn.commit()
    conn.close()

