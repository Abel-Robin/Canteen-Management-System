
import mysql.connector

# DATABASE CONNECTION
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="abelrobin1234",
    database="canteen_db"
)

cursor = mydb.cursor()


# 1. DISPLAY ALL ITEMS
def display_items():
    cursor.execute("SELECT * FROM menu_items")
    records = cursor.fetchall()

    print("\n========== MENU ITEMS ==========")
    print("ID | NAME | CATEGORY | PRICE | STOCK")
    print("--------------------------------")

    if not records:
        print("No items found!")

    for row in records:
        print(row)


# 2. ADD NEW ITEM
def add_item():
    print("\n--- ADD NEW ITEM ---")

    name = input("Enter item name: ")
    category = input("Enter category: ")
    price = float(input("Enter price: "))
    stock = int(input("Enter stock: "))

    sql = """
    INSERT INTO menu_items
    (item_name, category, price, stock)
    VALUES (%s, %s, %s, %s)
    """

    values = (name, category, price, stock)

    cursor.execute(sql, values)
    mydb.commit()

    print("Item added successfully!")


# 3. UPDATE ITEM PRICE
def update_price():
    display_items()

    item_id = int(input("\nEnter item ID to update: "))
    price = float(input("Enter new price: "))

    sql = "UPDATE menu_items SET price = %s WHERE item_id = %s"

    cursor.execute(sql, (price, item_id))
    mydb.commit()

    if cursor.rowcount > 0:
        print("Price updated successfully!")
    else:
        print("Item ID not found!")


# 4. UPDATE ITEM STOCK
def update_stock():
    display_items()

    item_id = int(input("\nEnter item ID to update: "))
    stock = int(input("Enter new stock: "))

    sql = "UPDATE menu_items SET stock = %s WHERE item_id = %s"

    cursor.execute(sql, (stock, item_id))
    mydb.commit()

    if cursor.rowcount > 0:
        print("Stock updated successfully!")
    else:
        print("Item ID not found!")


# 5. DELETE ITEM
def delete_item():
    display_items()

    item_id = int(input("\nEnter item ID to delete: "))

    confirm = input("Are you sure? (yes/no): ")

    if confirm.lower() == "yes":

        sql = "DELETE FROM menu_items WHERE item_id = %s"

        cursor.execute(sql, (item_id,))
        mydb.commit()

        if cursor.rowcount > 0:
            print("Item deleted successfully!")
        else:
            print("Item ID not found!")

    else:
        print("Deletion cancelled.")


# MAIN MENU
while True:

    print("\n================================")
    print("     CANTEEN MANAGEMENT SYSTEM")
    print("================================")
    print("1. Display Menu")
    print("2. Add Item")
    print("3. Update Price")
    print("4. Update Stock")
    print("5. Delete Item")
    print("6. Exit")
    print("================================")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_items()

    elif choice == "2":
        add_item()

    elif choice == "3":
        update_price()

    elif choice == "4":
        update_stock()

    elif choice == "5":
        delete_item()

    elif choice == "6":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice! Please try again.")


# CLOSE DATABASE CONNECTION
cursor.close()
mydb.close()

print("Database connection closed.")
