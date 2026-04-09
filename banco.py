import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE usuarios(
id INTEGER PRIMARY KEY AUTOINCREMENT,
nome TEXT,
email TEXT,
senha TEXT
)
""")

cursor.execute("""
CREATE TABLE produtos(
id INTEGER PRIMARY KEY AUTOINCREMENT,
nome TEXT,
preco REAL
)
""")

cursor.execute("""
CREATE TABLE chamados(
id INTEGER PRIMARY KEY AUTOINCREMENT,
cliente TEXT,
problema TEXT
)
""")

conn.commit()
conn.close()

print("Banco criado com sucesso!")