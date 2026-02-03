import mysql.connector as mc

try:
    con = mc.connect(host="localhost", user="root", password="aadeesh123")
    cur = con.cursor()
    cur.execute("CREATE DATABASE IF NOT EXISTS LibraryManagement")
    print("Database 'LibraryManagement' created successfully")
except Exception as E:
    print("Error while creating database: ", E)
finally:
    cur.close()
    con.close()
