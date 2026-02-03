import mysql.connector as mc

# -------------------- MySQL Connection --------------------
def get_connection():
    return mc.connect(
        host="localhost",
        user="root",
        password="aadeesh123",
        database="LibraryManagement"
    )

# -------------------- Add Book --------------------
def AddBook():
    con = get_connection()
    cur = con.cursor()
    try:
        book_id = int(input("Enter Book ID: "))
        name = input("Enter Book Name: ")
        author = input("Enter Author Name: ")
        publication = input("Enter Publication Name: ")
        price = float(input("Enter Price: "))
        quantity = int(input("Enter Quantity: "))
        sql = """INSERT INTO books 
                 (BookID, Name, Author, Publication, Price, Quantity) 
                 VALUES (%s, %s, %s, %s, %s, %s)"""
        data = (book_id, name, author, publication, price, quantity)
        cur.execute(sql, data)
        con.commit()
        print("✅ Book Inserted Successfully!")
    except mc.Error as err:
        print(f"❌ Error: {err}")
    finally:
        cur.close()
        con.close()

# -------------------- Delete Book --------------------
def DeleteBook():
    con = get_connection()
    cur = con.cursor()
    try:
        book_id = int(input("Enter Book ID to Delete: "))
        sql = "DELETE FROM books WHERE BookID = %s"
        cur.execute(sql, (book_id,))
        con.commit()
        if cur.rowcount > 0:
            print("✅ Book deleted successfully!")
        else:
            print("⚠ No matching Book ID found!")
    except mc.Error as err:
        print(f"❌ Error: {err}")
    finally:
        cur.close()
        con.close()

# -------------------- Update Book --------------------
def UpdateBook():
    con = get_connection()
    cur = con.cursor()
    try:
        book_id = int(input("Enter Book ID to Update: "))
        field = input("Which Field To Update? (Name/Author/Publication/Price/Quantity/Remark): ").lower()

        valid_fields = ['name', 'author', 'publication', 'price', 'quantity', 'remark']
        if field not in valid_fields:
            print("⚠ Invalid Choice!")
            return

        new_value = input(f"Enter New Value for {field}: ")
        if field in ['price']:
            new_value = float(new_value)
        elif field in ['quantity']:
            new_value = int(new_value)

        sql = f"UPDATE books SET {field} = %s WHERE BookID = %s"
        cur.execute(sql, (new_value, book_id))
        con.commit()

        if cur.rowcount > 0:
            print("✅ Book updated successfully!")
        else:
            print("⚠ No matching Book ID found!")
    except mc.Error as err:
        print(f"❌ Error: {err}")
    finally:
        cur.close()
        con.close()

# -------------------- Search Book --------------------
def SearchBook():
    con = get_connection()
    cur = con.cursor()
    try:
        book_id = int(input("Enter Book ID to Search: "))
        sql = "SELECT * FROM books WHERE BookID = %s"
        cur.execute(sql, (book_id,))
        rs = cur.fetchall()
        if rs:
            for row in rs:
                print(row)
        else:
            print("⚠ Book not found!")
    except mc.Error as err:
        print(f"❌ Error: {err}")
    finally:
        cur.close()
        con.close()

# -------------------- List Books --------------------
def ListBooks():
    con = get_connection()
    cur = con.cursor()
    try:
        print("\n--- List Books Options ---")
        print("1. List All Books")
        print("2. List Books by Author")
        print("3. List Books by Price Range")
        print("4. List Books by Publication")
        ch = input("Enter your choice: ")

        if ch == '1':
            cur.execute("SELECT * FROM books")
        elif ch == '2':
            author = input("Enter Author Name: ")
            cur.execute("SELECT * FROM books WHERE Author = %s", (author,))
        elif ch == '3':
            low = float(input("Enter Lower Price: "))
            high = float(input("Enter Upper Price: "))
            cur.execute("SELECT * FROM books WHERE Price BETWEEN %s AND %s", (low, high))
        elif ch == '4':
            publication = input("Enter Publication Name: ")
            cur.execute("SELECT * FROM books WHERE Publication = %s", (publication,))
        else:
            print("⚠ Invalid Choice!")
            return

        rs = cur.fetchall()
        if rs:
            for row in rs:
                print(row)
        else:
            print("⚠ No books found!")
    except mc.Error as err:
        print(f"❌ Error: {err}")
    finally:
        cur.close()
        con.close()

# -------------------- Main Function --------------------
while True:
        print("\n--- Books Table Operations ---")
        print("1. Add Book")
        print("2. Delete Book")
        print("3. Update Book")
        print("4. Search Book by ID")
        print("5. List Books")
        print("6. Back to Home Page")

        choice = input("Enter your choice: ")

        if choice == '1':
            AddBook()
        elif choice == '2':
            DeleteBook()
        elif choice == '3':
            UpdateBook()
        elif choice == '4':
            SearchBook()
        elif choice == '5':
            ListBooks()
        elif choice == '6':
            print("🔙 Returning to Home Page...")
            break
        else:
            print("⚠ Invalid choice!")

