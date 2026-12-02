import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "system.db")
conn = sqlite3.connect(DB_PATH)
c = conn.cursor()

c.execute("PRAGMA foreign_keys = ON; ")

menu = """
----------------------------------
 ONLINE STORE CLI - DATABASE MENU
----------------------------------
1 - Show all products (JOIN with Category)
2 - Show order details (Multi-table JOIN)
3 - Add a new product (CREATE)
4 - Update a product based on ID (UPDATE)
5 - Delete a product based on ID (DELETE)
6 - Add a new order (CREATE)
7 - Stop / Exit
"""
while True:
    print(menu)
    try:
        option = int(input("Enter one option: "))
    except ValueError:
        print("Invalid input. Please enter a number from 1 to 7.")
        continue

    if option == 1:
        c.execute("""
            SELECT PRODUCT.product_id, PRODUCT.name, PRODUCT.price, CATEGORY.name FROM PRODUCT
            INNER JOIN CATEGORY ON PRODUCT.category_id = CATEGORY.category_id
            ORDER BY PRODUCT.product_id ASC
        """)
        rows = c.fetchall()
        print("\n--- All Products ---")
        for row in rows:
            print(
                f"Product ID: {row[0]} | Name: {row[1]} | "
                f"Price: ${row[2]:.3f} | Category: {row[3]}"
            )
    elif option == 2:
        c.execute("""
            SELECT ORDERS.order_id,
                   ORDERS.order_date,
                   ORDERS.status,
                   cust_user.name AS customr_name,
                   emp_user.name AS employee_name,
                   PAYMENT.amount,
                   PAYMENT.method
            FROM ORDERS
            INNER JOIN CUSTOMER ON ORDERS.customer_id = CUSTOMER.user_id
            INNER JOIN USER AS cust_user ON CUSTOMER.user_id = cust_user.user_id
            INNER JOIN EMPLOYEE ON ORDERS.employee_id = EMPLOYEE.user_id
            INNER JOIN USER AS emp_user ON EMPLOYEE.user_id = emp_user.user_id
            LEFT JOIN PAYMENT ON ORDERS.order_id = PAYMENT.order_id
            ORDER BY ORDERS.order_id ASC
        """)
        rows = c.fetchall()
        print("\n--- All Orders (Full Details) ---")
        for row in rows:
            amount_str = f"${row[5]:.2f}" if row[5] is not None else "Unpaid"
            method_str = row[6] if row[6] is not None else "N/A"
            print(
                f"Order ID: {row[0]} | Date: {row[1]} | Status: {row[2]} | "
                f"Customer: {row[3]} | Handled By: {row[4]} | "
                f"Total: {amount_str} ({method_str})"
            )
    elif option == 3:
        try:
            c.execute("SELECT category_id, name FROM CATEGORY ORDER BY category_id ASC")
            print("\nAvailable Categories:")
            for cat in c.fetchall():
                print(f"    {cat[0]} - {cat[1]}")
            pid = int(input("\nEnter new product ID: "))
            pname = input("Enter product name: ")
            price = float(input("Enter product price:"))
            cat_id = int(input("Enter category ID: "))

            c.execute(
                "INSERT INTO PRODUCT (product_id, name, price, category_id) VALUES (?, ?, ?, ?)",
                (pid, pname, price, cat_id),
            )
            conn.commit()
            print(f"Sucess: '{pname}' added to PRODUCT.")
        except sqlite3.IntegrityError as err:
            conn.rollback()
            print(f"Databse Constraint Error: {err} (Check unique product ID and valud category ID).")
        except ValueError:
            print("Invalid number entered. Product was not added")
    elif option == 4:
        try:
            pid = int(input("Enter product ID to modify: "))
            select = int(
                input("Which field do you want to update? (1-Name, 2-Price, 3-Category ID): ")
            )
            if select == 1:
                pname = input("Enter new product name: ")
                c.execute(
                    "UPDATE PRODUCT SET name = ? WHERE product_id = ?",
                    (pname, pid),
                )
            elif select == 2:
                price = float(input("Enter new price"))
                c.execute(
                    "UPDATE PRODUCT SET price = ? WHERE product_id = ?",
                    (price, pid),
                )
            elif select == 3:
                cat_id = int(input("Enter new category ID: "))
                c.execute(
                    "UPDATE PRODUCT SET category_id = ? WHERE product_id = ?",
                    (cat_id, pid),
                )
            else:
                print("Invalid selection.")
                continue
            if c.rowcount == 0:
                print(f"No product found with ID {pid}.")
            else:
                conn.commit()
                print(f"Success: Product ID {pid} updated.")
        except sqlite3.IntegrityError as err:
            conn.rollback()
            print(f"Database Constraint Error: {err} (Invalid category ID).")
        except ValueError:
            print("Invalid input value.")
    elif option == 5:
        try:
            pid = int(input("Enter product ID to delete: "))
            c.execute("DELETE FROM PRODUCT WHERE product_id = ?", (pid,))

            if c.rowcount == 0:
                print(f"No product found with ID {pid}.")
            else:
                conn.commit()
                print(f"Success: Product ID {pid} deleted.")
        except sqlite3.IntegrityError as err:
            conn.rollback()
            print(
                f"Cannot delete Product ID {pid} due to a Foriegn Key constraint ({err}). "
                "This product is referenced in ORDER_ITEMS or PRODUCT_SUPPLIERS."
            )
        except ValueError:
            print("Invalid product ID.")

    elif option == 6:
        try:
            oid = int(input("Enter new order ID (e.g., 1011): "))
            odate = input("Enter order date (YYYY-MM-DD): ")
            status = input("Enter order status (Pending/Processing/Shipped/Delivered): ")
            cust_id = int(input("Enter customer user_id (1-10): "))
            emp_id = int(input("Enter employee user_id (11-20): "))

            c.execute(
                "INSERT INTO ORDERS (order_id, order_date, status, customer_id, employee_id) VALUES (?, ?, ?, ?, ?)",
                (oid, odate, status, cust_id, emp_id),
            )
            conn.commit()
            print(f"Success: Order {oid} created.")
        except sqlite3.IntegrityError as err:
            conn.rollback()
            print(f"Database Constraint Error: {err} (Verify unique order_id and valid customer/employee IDs).")
        except ValueError:
            print("Invalid number entered. Order was not created.")

    elif option == 7:
        print("Closing database connection. Goodbye!")
        break

    else:
        print("Invalid option. Please choose 1-7.")

c.close()
conn.close()