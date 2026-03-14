import sqlite3

conn = sqlite3.connect("edinburgh.db")

print("Database terhubung")

conn.close()