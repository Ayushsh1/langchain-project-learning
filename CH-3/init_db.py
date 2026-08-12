import sqlite3

conn = sqlite3.connect('SalesDB/sales.db')

cursor = conn.cursor()


cursor.execute('''
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT NOT NULL,
    product_name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL,
    total REAL NOT NULL
)
''')


cursor.execute('''
INSERT INTO sales (customer_name, product_name, quantity, price, total)
VALUES
    ('John Doe', 'Product A', 2, 10.0, 20.0),
    ('Jane Smith', 'Product B', 1, 15.0, 15.0),
    ('Alice Johnson', 'Product C', 3, 7.5, 22.5)
''')


conn.commit()
conn.close()    
