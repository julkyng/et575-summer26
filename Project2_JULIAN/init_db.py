import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "system.db")

sqliteConnection = None

try:
    sqliteConnection = sqlite3.connect(DB_PATH)
    cursor = sqliteConnection.cursor()
    print("DB Init:", DB_PATH)

    cursor.execute("PRAGMA foreign_keys = ON;")
    tables_to_drop = [
        "PRODUCT_SUPPLIERS",
        "ORDER_ITEMS",
        "PAYMENT",
        "ORDERS",
        "PRODUCT",
        "SUPPLIER",
        "CATEGORY",
        "EMPLOYEE",
        "CUSTOMER",
        "USER",

    ]
    for table in tables_to_drop:
        cursor.execute(f"DROP TABLE IF EXISTS {table}")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS USER(
        user_id INTEGER PRIMARY KEY NOT NULL,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL)
    
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS CUSTOMER(
        user_id INTEGER PRIMARY KEY NOT NULL,
        address TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES USER(user_id) ON DELETE CASCADE)
    
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS EMPLOYEE(
    user_id INTEGER PRIMARY KEY NOT NULL,
    job_title TEXT NOT NULL,
    salary REAL NOT NULL,
    FOREIGN KEY (user_id) REFERENCES USER(user_id) ON DELETE CASCADE)
    
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS CATEGORY(
        category_id INTEGER PRIMARY KEY NOT NULL,
        name TEXT UNIQUE NOT NULL)
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS SUPPLIER(
        supplier_id INTEGER PRIMARY KEY NOT NULL,
        name TEXT NOT NULL,
        phone TEXT UNIQUE NOT NULL
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS PRODUCT(
        product_id INTEGER PRIMARY KEY NOT NULL,
        name TEXT NOT NULL,
        price REAL NOT NULL,
        category_id INTEGER NOT NULL,
        FOREIGN KEY (category_id) REFERENCES CATEGORY(category_id)
    )
    
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ORDERS (
        order_id INTEGER PRIMARY KEY NOT NULL,
        order_date TEXT NOT NULL,
        status TEXT NOT NULL,
        customer_id INTEGER NOT NULL,
        employee_id INTEGER NOT NULL,
        FOREIGN KEY (customer_id) REFERENCES CUSTOMER(user_id),
        FOREIGN KEY (employee_id) REFERENCES EMPLOYEE(user_id)
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS PAYMENT (
        payment_id INTEGER PRIMARY KEY NOT NULL,
        amount REAL NOT NULL,
        method TEXT NOT NULL,
        order_id INTEGER UNIQUE NOT NULL,
        FOREIGN KEY (order_id) REFERENCES ORDERS(order_id)
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ORDER_ITEMS (
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    PRIMARY KEY (order_id, product_id),
    FOREIGN KEY (order_id) REFERENCES ORDERS(order_id),
    FOREIGN KEY (product_id) REFERENCES PRODUCT(product_id)
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS PRODUCT_SUPPLIERS (
        product_id INTEGER NOT NULL,
        supplier_id INTEGER NOT NULL,
        supply_price REAL NOT NULL,
        PRIMARY KEY (product_id, supplier_id),
        FOREIGN KEY (product_id) REFERENCES PRODUCT(product_id),
        FOREIGN KEY (supplier_id) REFERENCES SUPPLIER(supplier_id)
    )
    """)
    print("All 10 tables created succesfully.")

    users_data = [
        (1, "Alice Chains", "alice.chains@email.com"),
        (2, "Theo Von", "theo.von@email.com"),
        (3, "Can Ster", "can.ster@email.com"),
        (4, "Don Toliver", "don.toliver@email.com"),
        (5, "Priya Khan", "priya.khan@email.com"),
        (6, "Devin Booker", "devin.booker@email.com"),
        (7, "Carlos Castro", "carlos.castro@email.com"),
        (8, "Jason Duval", "jason.duval@email.com"),
        (9, "Lucia Caminos", "lucia.caminos@email.com"),
        (10, "Lori Sam", "lori.sam@email.com"),
        (11, "John Doe", "j.doe@onlinestore.com"),
        (12, "Pat Cho", "p.cho@onlinestore.com"),
        (13, "Lily Silly", "l.silly@onlinestore.com"),
        (14, "Ash Kash", "a.kash@onlinestore.com"),
        (15, "Brian Castro", "b.castro@onlinestore.com"),
        (16, "Wendy Pho", "w.pho@onlinestore.com"),
        (17, "Henry Kane", "h.kane@onlinestore.com"),
        (18, "Pete Khan", "p.khan@onlinestore.com"),
        (19, "Benji Bricks", "b.bricks@onlinestore.com"),
        (20, "Frankie Turn","f.turn@onlinestore.com"),
    ]
    for row in users_data:
        cursor.execute(
            "INSERT INTO USER (user_id, name, email) VALUES (?, ?, ?)",
            row,
        )
    customers_data = [
        (1, "101 Maple Ave, Queens, NY 11364"),
        (2, "245 Broadway, New York, NY 10007"),
        (3, "88-14 Queens Blvd, Elmhurst, NY 11373"),
        (4, "412 Atlantic Ave, Brooklyn, NY 11217"),
        (5, "19 Northern Blvd, Bayside, NY 11361"),
        (6, "730 Grand Concourse, Bronx, NY 10451"),
        (7, "55 Austin St, Forest Hills, NY 11373"),
        (8, "902 Steinway St, Astoria, NY 11103"),
        (9, "314 Victory Blvd, Staten Island, NY 10301"),
        (10, "678 Flatbush Ave, Brooklyn, NY 11225"),
    ]
    for row in customers_data:
        cursor.execute(
            "INSERT INTO CUSTOMER (user_id, address) VALUES (?, ?)",
            row,
        )
    employees_data = [
        (11, "Fulfillment Specialist", 52000.00),
        (12, "Order Operations Lead", 68000.00),
        (13, "Warehouse Associate", 46500.00),
        (14, "Customer Support Rep", 49000.00),
        (15, "Logistics Coordinator", 61000.00),
        (16, "Inventory Manager", 72000.00),
        (17, "Shipping Clerk", 45000.00),
        (18, "Quality Assurance Tech", 55000.00),
        (19, "Returns Specialist", 48000.00),
        (20, "Systems Analyst", 84000.00),
    ]
    for row in employees_data:
        cursor.execute(
            "INSERT INTO EMPLOYEE (user_id, job_title, salary) VALUES (?, ?, ?)",
            row,
        )
    categories_data = [
        (1, "Laptops & Computers"),
        (2, "Smartphones & Tablets"),
        (3, "Audio & Headphones"),
        (4, "Computer Peripherals"),
        (5, "Networking & Security"),
        (6, "Monitors & Displays"),
        (7, "Storage & Drives"),
        (8, "Smart Home Devices"),
        (9, "Gaming Accessories"),
        (10, "Cables & Adapters"),
    ]
    for row in categories_data:
        cursor.execute(
            "INSERT INTO CATEGORY (category_id, name) VALUES (?, ?)",
            row,
        )
    suppliers_data = [
        (1, "Apex Tech Distribution", "212-555-0101"),
        (2, "Global Silicon Wholesale", "212-555-0102"),
        (3, "Metro East Electronics", "718-555-0103"),
        (4, "Pacific Rim Hardware", "310-555-0104"),
        (5, "Vanguard Component Supply", "646-555-0105"),
        (6, "Keystone Peripherals Inc", "917-555-0106"),
        (7, "Horizon Digital Logistics", "201-555-0107"),
        (8, "Summit Enterprise Gear", "516-555-0108"),
        (9, "BlueWave Audio Imports", "347-555-0109"),
        (10, "Ironclad Cyber Devices", "914-555-0110"),
    ]
    for row in suppliers_data:
        cursor.execute(
            "INSERT INTO SUPPLIER (supplier_id, name, phone) VALUES (?, ?, ?)",
            row,
        )
    products_data = [
        (1, "ProBook 15 Laptop", 1199.99, 1),
        (2, "GalaxyNova X12 Phone", 899.50, 2),
        (3, "NoiseCancel Pro Headphones", 249.99, 3),
        (4, "Mechanical RGB Keyboard", 129.99, 4),
        (5, "Hardware Security Key USB-C", 55.00, 5),
        (6, "UltraWide 34-Inch Monitor", 479.00, 6),
        (7, "NVMe 2TB External SSD", 169.99, 7),
        (8, "Smart Wi-Fi Thermostat", 139.00, 8),
        (9, "Wireless Pro Gaming Mouse", 89.99, 9),
        (10, "Thunderbolt 4 Braided Cable", 34.99, 10),
    ]
    for row in products_data:
        cursor.execute(
            "INSERT INTO PRODUCT (product_id, name, price, category_id) VALUES (?, ?, ?, ?)",
            row,
        )
    orders_data = [
        (1001, "2026-11-01", "Delivered", 1, 11),
        (1002, "2026-11-02", "Delivered", 2, 12),
        (1003, "2026-11-03", "Delivered", 3, 13),
        (1004, "2026-11-05", "Shipped", 4, 14),
        (1005, "2026-11-06", "Shipped", 5, 15),
        (1006, "2026-11-08", "Delivered", 6, 16),
        (1007, "2026-11-10", "Processing", 7, 17),
        (1008, "2026-11-11", "Delivered", 8, 18),
        (1009, "2026-11-12", "Shipped", 9, 19),
        (1010, "2026-11-14", "Processing", 10, 20),
    ]
    for row in orders_data:
        cursor.execute(
            "INSERT INTO ORDERS (order_id, order_date, status, customer_id, employee_id) VALUES (?, ?, ?, ?, ?)",
            row,
        )
    payments_data = [
        (5001, 1199.99, "Credit Card", 1001),
        (5002, 899.50, "PayPal", 1002),
        (5003, 249.99, "Debit Card", 1003),
        (5004, 129.99, "Credit Card", 1004),
        (5005, 110.00, "Apple Pay", 1005),
        (5006, 479.00, "Credit Card", 1006),
        (5007, 169.99, "Debit Card", 1007),
        (5008, 139.00, "PayPal", 1008),
        (5009, 179.98, "Credit Card", 1009),
        (5010, 69.98, "Credit Card", 1010),
    ]
    for row in payments_data:
        cursor.execute(
            "INSERT INTO PAYMENT (payment_id, amount, method, order_id) VALUES (?, ?, ?, ?)",
            row,
        )
    order_items_data = [
        (1001, 1, 1),
        (1002, 2, 1),
        (1003, 3, 1),
        (1004, 4, 1),
        (1005, 5, 2),
        (1006, 6, 1),
        (1007, 7, 1),
        (1008, 8, 1),
        (1009, 9, 2),
        (1010, 10, 2),
    ]
    for row in order_items_data:
        cursor.execute(
            "INSERT INTO ORDER_ITEMS (order_id, product_id, quantity) VALUES (?, ?, ?)",
            row,
        )
    product_suppliers_data = [
        (1, 1, 850.00),
        (2, 2, 620.00),
        (3, 9, 140.00),
        (4, 6, 72.00),
        (5, 10, 28.00),
        (6, 4, 310.00),
        (7, 7, 105.00),
        (8, 3, 82.00),
        (9, 5, 48.00),
        (10, 8, 12.50),
    ]
    for row in product_suppliers_data:
        cursor.execute(
            "INSERT INTO PRODUCT_SUPPLIERS (product_id, supplier_id, supply_price) VALUES (?, ?, ?)",
            row,
        )
    sqliteConnection.commit()
    print("Data injection complete. Verification row counts:")
    all_tables = [
        "USER", "CUSTOMER", "EMPLOYEE", "CATEGORY", "SUPPLIER",
        "PRODUCT", "ORDERS", "PAYMENT", "ORDER_ITEMS", "PRODUCT_SUPPLIERS"
    ]
    for tbl in all_tables:
        cursor.execute(f"SELECT COUNT(*) FROM {tbl}")
        rows = cursor.fetchall()
        print(f" - {tbl}: {rows[0][0]} records")

except sqlite3.Error as error:
    print("Error occurred -", error)
    if sqliteConnection:
        sqliteConnection.rollback()

finally:
    if sqliteConnection:
        sqliteConnection.close()
        print("SQLite Connection closed")