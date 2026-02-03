import mysql.connector as mc
from datetime import date

# -------------------- MySQL Connection --------------------
def get_connection():
    return mc.connect(
        host="localhost",
        user="root",
        password="aadeesh123",
        database="LibraryManagement"
    )

# -------------------- Issue a Book --------------------
def IssueBook():
    con = get_connection()
    cur = con.cursor()
    try:
        BookID = int(input("Enter Book ID: "))

        # 1) Fetch book
        cur.execute("SELECT * FROM books WHERE BookID = %s", (BookID,))
        BookData = cur.fetchone()
        if not BookData:
            print("⚠ No book found with this ID!")
            return

        # 2) Availability check
        cur.execute("SELECT 1 FROM IssuedBooksTable WHERE BookID = %s LIMIT 1", (BookID,))
        busy = cur.fetchone()
        if busy:
            print("❌ Book NOT AVAILABLE (already issued)!")
            return

        # 3) Show book details
        print("\n--- Book Details ---")
        print("BookID:", BookData[0])
        print("Name:", BookData[1])
        print("Author:", BookData[2])
        print("Publication:", BookData[3])
        print("Price:", BookData[4])
        print("Quantity:", BookData[5])

        # 4) Member details
        MemberID = int(input("Enter Member ID: "))
        cur.execute("SELECT * FROM MembersTable WHERE MemberID = %s", (MemberID,))
        MemberData = cur.fetchone()
        if not MemberData:
            print("⚠ No member found with this ID!")
            return

        print("\n--- Member Details ---")
        print("MemberID:", MemberData[0])
        print("MemDate:", MemberData[1])
        print("Name:", MemberData[2])
        print("Gender:", MemberData[3])
        print("Address:", MemberData[4])
        print("Contact:", MemberData[5])
        print("Occupation:", MemberData[6])
        print("MemFees:", MemberData[7])

        # 5) Take NumDays input
        NumDays = int(input("Enter Number of Days for issue: "))

        # 6) Insert issue record
        IssueDate = date.today()
        sql = """
            INSERT INTO IssuedBooksTable (MemberID, BookID, IssueDate, NumDays)
            VALUES (%s, %s, %s, %s)
        """
        cur.execute(sql, (MemberID, BookID, IssueDate, NumDays))
        con.commit()

        print("\n✅ Book issued successfully.")
        print("Issue Date:", IssueDate)
        print("Number of Days:", NumDays)
    except mc.Error as err:
        print(f"❌ Error: {err}")
    finally:
        cur.close()
        con.close()

# -------------------- Issue List --------------------
def IssueList():
    con = get_connection()
    cur = con.cursor()
    try:
        print("\n--- Issue List Options ---")
        print("1. List All Issued Books")
        print("2. List Issued Books by Member ID")
        print("3. List Issued Books by Book ID")
        
        choice = input("Enter your choice: ")

        if choice == '1':
            cur.execute("SELECT * FROM IssuedBooksTable")
            rs = cur.fetchall()
            if rs:
                for row in rs:
                    print(row)
            else:
                print("⚠ No books issued yet!")

        elif choice == '2':
            member_id = int(input("Enter Member ID: "))
            cur.execute("SELECT * FROM IssuedBooksTable WHERE MemberID = %s", (member_id,))
            rs = cur.fetchall()
            if rs:
                for row in rs:
                    print(row)
                print("\n--- Book Details for this Member ---")
                for issue in rs:
                    cur.execute("SELECT * FROM books WHERE BookID = %s", (issue[2],))
                    book = cur.fetchone()
                    if book:
                        print(book)
            else:
                print("⚠ No issues found for this Member ID.")

        elif choice == '3':
            book_id = int(input("Enter Book ID: "))
            cur.execute("SELECT * FROM IssuedBooksTable WHERE BookID = %s", (book_id,))
            rs = cur.fetchall()
            if rs:
                for row in rs:
                    print(row)
                print("\n--- Member Details for this Book ---")
                for issue in rs:
                    cur.execute("SELECT * FROM MembersTable WHERE MemberID = %s", (issue[1],))
                    member = cur.fetchone()
                    if member:
                        print(member)
            else:
                print("⚠ No issues found for this Book ID.")

        else:
            print("⚠ Invalid choice!")
    except mc.Error as err:
        print(f"❌ Error: {err}")
    finally:
        cur.close()
        con.close()

# -------------------- Main Function --------------------
while True:
        print("\n--- Issued Books Table Operations ---")
        print("1. Issue Book")
        print("2. Issue List")
        print("3. Back to Home Page")

        choice = input("Enter your choice: ")

        if choice == '1':
            IssueBook()
        elif choice == '2':
            IssueList()
        elif choice == '3':
            print("🔙 Returning to Home Page...")
            break
        else:
            print("⚠ Invalid choice!")
