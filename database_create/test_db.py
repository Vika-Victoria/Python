import sqlite3


connection = sqlite3.connect('shop.db')
cursor = connection.cursor()

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS products (
#     id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
#     name TEXT NOT NULL,
#     price REAL,
#     quantity INTEGER
# )
# """)

# products = [
#     ("Samsung Galaxy S25", 1000, 8),
#     ("MacBook Air M4", 1500, 3),
#     ("iPad Pro", 1100, 4),
#     ("AirPods Pro 2", 250, 10),
#     ("Apple Watch Series 11", 400, 6)
# ]

# cursor.executemany("""
#     INSERT INTO products (name, price, quantity)
#     VALUES (?, ?, ?)
# """, products)

# cursor.execute("SELECT * FROM products")
# for item in cursor.fetchall():
#     print(item)

# connection.commit()
# connection.close()



cursor.execute("SELECT * FROM products")

cursor.execute("SELECT * FROM products WHERE price > 500")

for item in cursor.fetchall():
    print(item)

connection.close()





print("\n2. Від дешевшого до дорожчого:")
cursor.execute("SELECT * FROM products ORDER BY price ASC")
print(cursor.fetchall())

print("\n3. Від дорожчого до дешевшого:")
cursor.execute("SELECT * FROM products ORDER BY price DESC")
print(cursor.fetchall())

print("\n4. Перші 3 товари:")
cursor.execute("SELECT * FROM products LIMIT 3")
print(cursor.fetchall())

print("\n5. Три найдорожчі товари:")
cursor.execute("SELECT * FROM products ORDER BY price DESC LIMIT 3")
print(cursor.fetchall())

print("\n6. Ціна від 500 до 1500:")
cursor.execute("SELECT * FROM products WHERE price BETWEEN 500 AND 1500")
print(cursor.fetchall())

print("\n7. Кількість від 3 до 10:")
cursor.execute("SELECT * FROM products WHERE quantity BETWEEN 3 AND 10")
print(cursor.fetchall())

print("\n8. Комбінований запит:")
cursor.execute("""
    SELECT * FROM products
    WHERE price BETWEEN 500 AND 2000
    ORDER BY price DESC
    LIMIT 2
""")
print(cursor.fetchall())

connection.close()


import sqlite3

connection = sqlite3.connect('/home/viktoria/python-learning/shop.db')
cursor = connection.cursor()

print("\n1. Усі товари:")
cursor.execute("SELECT * FROM products")
print(cursor.fetchall())

print("\n2. Від дешевшого до дорожчого:")
cursor.execute("SELECT * FROM products ORDER BY price ASC")
print(cursor.fetchall())

print("\n3. Від дорожчого до дешевшого:")
cursor.execute("SELECT * FROM products ORDER BY price DESC")
print(cursor.fetchall())

print("\n4. Перші 3 товари:")
cursor.execute("SELECT * FROM products LIMIT 3")
print(cursor.fetchall())

print("\n5. Три найдорожчі товари:")
cursor.execute("SELECT * FROM products ORDER BY price DESC LIMIT 3")
print(cursor.fetchall())

print("\n6. Ціна від 500 до 1500:")
cursor.execute("SELECT * FROM products WHERE price BETWEEN 500 AND 1500")
print(cursor.fetchall())

print("\n7. Кількість від 3 до 10:")
cursor.execute("SELECT * FROM products WHERE quantity BETWEEN 3 AND 10")
print(cursor.fetchall())

print("\n8. Комбінований запит:")
cursor.execute("""
    SELECT * FROM products
    WHERE price BETWEEN 500 AND 2000
    ORDER BY price DESC
    LIMIT 2
""")
print(cursor.fetchall())

connection.close()