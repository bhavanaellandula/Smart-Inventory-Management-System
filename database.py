import sqlite3

def get_db_connection():

    conn = sqlite3.connect("inventory.db")

    conn.row_factory = sqlite3.Row

    return conn
def create_products_table():

    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS products (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            category TEXT NOT NULL,

            price REAL NOT NULL,

            quantity INTEGER NOT NULL,

            min_stock INTEGER NOT NULL

        )
    """)

    conn.commit()

    conn.close()
if __name__ == "__main__":

    create_products_table()

    print("Database and Products Table Created Successfully!")

def get_all_products():

    conn = get_db_connection()

    products = conn.execute(
        "SELECT * FROM products"
    ).fetchall()

    conn.close()

    return products

def add_product(name, category, price, quantity, min_stock):

    conn = get_db_connection()

    conn.execute("""
        INSERT INTO products (name, category, price, quantity, min_stock)
        VALUES (?, ?, ?, ?, ?)
    """, (name, category, price, quantity, min_stock))

    conn.commit()
    conn.close()

def get_product_by_id(product_id):
    conn = get_db_connection()
    product = conn.execute(
        "SELECT * FROM products WHERE id = ?",
        (product_id,)
    ).fetchone()
    conn.close()
    return product


def update_product(product_id, name, category, price, quantity, min_stock):
    conn = get_db_connection()
    conn.execute("""
        UPDATE products
        SET name = ?, category = ?, price = ?, quantity = ?, min_stock = ?
        WHERE id = ?
    """, (name, category, price, quantity, min_stock, product_id))
    conn.commit()
    conn.close()

def delete_product(product_id):
    conn = get_db_connection()
    conn.execute(
        "DELETE FROM products WHERE id = ?",
        (product_id,)
    )
    conn.commit()
    conn.close()

def search_products(search_term):
    conn = get_db_connection()

    products = conn.execute("""
        SELECT * FROM products
        WHERE name LIKE ? OR category LIKE ?
    """, (f"%{search_term}%", f"%{search_term}%")).fetchall()

    conn.close()
    return products

def get_low_stock_products():
    conn = get_db_connection()

    products = conn.execute("""
        SELECT * FROM products
        WHERE quantity <= min_stock
    """).fetchall()

    conn.close()
    return products

def add_stock(product_id, quantity):
    conn = get_db_connection()

    conn.execute("""
        UPDATE products
        SET quantity = quantity + ?
        WHERE id = ?
    """, (quantity, product_id))

    conn.commit()
    conn.close()

def remove_stock(product_id, quantity):
    conn = get_db_connection()

    conn.execute("""
        UPDATE products
        SET quantity = quantity - ?
        WHERE id = ? AND quantity >= ?
    """, (quantity, product_id, quantity))

    conn.commit()
    conn.close()

def create_sales_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            product_name TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            total_amount REAL NOT NULL,
            sale_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_products_table()
    create_sales_table()

    print("Database and Tables Created Successfully!")

def record_sale(product_id, quantity):

    conn = get_db_connection()

    product = conn.execute(
        "SELECT * FROM products WHERE id = ?",
        (product_id,)
    ).fetchone()

    if product is None or quantity <= 0:
        conn.close()
        return False

    if product['quantity'] < quantity:
        conn.close()
        return False

    unit_price = product['price']
    total_amount = unit_price * quantity

    conn.execute("""
        INSERT INTO sales
        (product_id, product_name, quantity, unit_price, total_amount)
        VALUES (?, ?, ?, ?, ?)
    """, (
        product_id,
        product['name'],
        quantity,
        unit_price,
        total_amount
    ))

    conn.execute("""
        UPDATE products
        SET quantity = quantity - ?
        WHERE id = ?
    """, (quantity, product_id))

    conn.commit()
    conn.close()

    return True

def get_all_sales():
    conn = get_db_connection()

    sales = conn.execute("""
        SELECT * FROM sales
        ORDER BY sale_date DESC
    """).fetchall()

    conn.close()
    return sales

def get_sales_summary():
    conn = get_db_connection()

    summary = conn.execute("""
        SELECT
            COUNT(*) AS total_sales,
            SUM(quantity) AS total_products_sold,
            SUM(total_amount) AS total_revenue
        FROM sales
    """).fetchone()

    conn.close()
    return summary

def get_dashboard_stats():
    conn = get_db_connection()

    total_products = conn.execute(
        "SELECT COUNT(*) FROM products"
    ).fetchone()[0]

    available_stock = conn.execute(
        "SELECT COALESCE(SUM(quantity), 0) FROM products"
    ).fetchone()[0]

    total_sales = conn.execute(
        "SELECT COALESCE(SUM(total_amount), 0) FROM sales"
    ).fetchone()[0]

    low_stock_items = conn.execute(
        "SELECT COUNT(*) FROM products WHERE quantity <= min_stock"
    ).fetchone()[0]

    conn.close()

    return {
        "total_products": total_products,
        "available_stock": available_stock,
        "total_sales": total_sales,
        "low_stock_items": low_stock_items
    }