import mysql.connector

def get_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="product_search"
    )
    return conn

def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id          INT AUTO_INCREMENT PRIMARY KEY,
            name        VARCHAR(100) NOT NULL,
            category    VARCHAR(50)  NOT NULL,
            brand       VARCHAR(50)  NOT NULL,
            price       DECIMAL(10,2) NOT NULL,
            rating      DECIMAL(3,1)  NOT NULL,
            in_stock    TINYINT(1)    DEFAULT 1,
            color       VARCHAR(30),
            weight      DECIMAL(5,2)
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

def insert_sample_data():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM products")
    if cursor.fetchone()[0] > 0:
        cursor.close()
        conn.close()
        return

    products = [
        ("iPhone 15",         "telefon",   "Apple",    45000, 4.8, 1, "qara",    0.17),
        ("Samsung S24",       "telefon",   "Samsung",  38000, 4.6, 1, "ağ",      0.17),
        ("Xiaomi 13",         "telefon",   "Xiaomi",   22000, 4.3, 1, "mavi",    0.19),
        ("MacBook Pro 14",    "noutbuk",   "Apple",    95000, 4.9, 1, "gümüşü",  1.60),
        ("Dell XPS 13",       "noutbuk",   "Dell",     72000, 4.5, 1, "qara",    1.20),
        ("Lenovo IdeaPad",    "noutbuk",   "Lenovo",   32000, 4.1, 0, "boz",     1.80),
        ("AirPods Pro",       "qulaqlıq",  "Apple",    14000, 4.7, 1, "ağ",      0.06),
        ("Sony WH-1000XM5",  "qulaqlıq",  "Sony",     18000, 4.8, 1, "qara",    0.25),
        ("JBL Tune 510",     "qulaqlıq",  "JBL",       4500, 4.0, 1, "mavi",    0.22),
        ("iPad Air 5",        "tablet",    "Apple",    42000, 4.7, 0, "ağ",      0.46),
        ("Samsung Tab S9",   "tablet",    "Samsung",  35000, 4.5, 1, "qara",    0.50),
        ("Huawei MatePad",   "tablet",    "Huawei",   18000, 4.2, 1, "gümüşü",  0.45),
        ("Logitech MX",      "siçan",     "Logitech",  2800, 4.6, 1, "qara",    0.14),
        ("Apple Magic Mouse","siçan",     "Apple",     7500, 4.3, 1, "ağ",      0.10),
        ("Razer DeathAdder", "siçan",     "Razer",     3500, 4.5, 1, "qara",    0.09),
    ]

    cursor.executemany("""
        INSERT INTO products (name, category, brand, price, rating, in_stock, color, weight)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """, products)

    conn.commit()
    cursor.close()
    conn.close()
    print("✅ Nümunə məlumatlar əlavə edildi.")

def get_categories():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT category FROM products ORDER BY category")
    categories = [row[0] for row in cursor.fetchall()]
    cursor.close()
    conn.close()
    return categories

def get_brands():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT brand FROM products ORDER BY brand")
    brands = [row[0] for row in cursor.fetchall()]
    cursor.close()
    conn.close()
    return brands

def add_product(name, category, brand, price, rating, in_stock, color, weight):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO products (name, category, brand, price, rating, in_stock, color, weight)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """, (name, category, brand, price, rating, in_stock, color, weight))
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return new_id

def delete_product(product_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM products WHERE id = %s", (product_id,))
    affected = cursor.rowcount
    conn.commit()
    cursor.close()
    conn.close()
    return affected > 0