from dataBase import create_tables
from sales import Sales 
from productManagement import Product
import analytics 

#Creates the CLI interface
def menu():
    print("\nInventory Management")
    print(" 1. Add Product")
    print(" 2. Delete Product")
    print(" 3. List Products")
    print(" 4. Update Stock")
    print(" 5. Update Price")
    print("Sales and Analytics")
    print(" 6. Record Sale")
    print(" 7. View Revenue")
    print(" 8. Low Stock")
    print(" 9. Top Sellers")
    print("Close Application")
    print(" 10. Exit")

create_tables()

#Loops and decides how user input will determine behavior of function  
while True: 
    menu()
    #Takes initial inputs for what the user wishes to do 
    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        c_name = name.replace(" ", "")
        price = float(input("Price: "))
        quantity = int(input("Quantity: "))
        Product.add_product(c_name, price, quantity)

    elif choice == "2":
        product_id = int(input("Product ID: "))
        Product.delete_product(product_id)

    elif choice == "3":
        print(Product.list_products())

    elif choice == "4":
        product_id = int(input("Product ID: "))
        quantity = int(input("Quantity: "))
        Product.update_stock(product_id, quantity)

    elif choice == "5":
        product_id = int(input("Product ID: "))
        price = float(input("Price: "))
        Product.update_price(product_id, price)

    elif choice == "6":
        product_id = int(input("Product ID: "))
        quantity = int(input("Quantity: "))
        Sales.record_sale(product_id, quantity)

    elif choice == "7":
        print("Total Revenue:", analytics.total_revenue())

    elif choice == "8":
        print("Low Stock:", analytics.low_stock())

    elif choice == "9":
        print("Top Sellers:", analytics.top_selling())

    elif choice == "10":
        break 

