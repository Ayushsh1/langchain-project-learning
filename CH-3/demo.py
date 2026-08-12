import sqlite3

conn = sqlite3.connect('SalesDB/sales.db')
cursor = conn.cursor()

cursor.execute('SELECT * FROM sales')
results = cursor.fetchall()
for row in results:
    print(row)

conn.close()