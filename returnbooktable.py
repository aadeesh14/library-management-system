import mysql.connector as mc
from datetime import date

try:
    con = mc.connect(
        host="localhost",
        user="root",
        password="aadeesh123",
        database="LibraryManagement"
    )
    cur = con.cursor()

    # -------------------- Return a Book --------------------
    def ReturnBook():
        BookID = int(input("Enter Book ID to return: "))
        MemberID = int(input("Enter Member ID: "))

        cur.execute("""
            SELECT MemberID, BookID, IssueDate
            FROM IssuedBooksTable
            WHERE BookID = %s AND MemberID = %s
            LIMIT 1
        """, (BookID, MemberID))
        issue = cur.fetchone()

        if not issue:
            print("This book is NOT currently issued to this member!")
            return

        mem_id, book_id_db, issue_date = issue

        print("\n--- Issue Record Found ---")
        print("MemberID:", mem_id)
        print("BookID:", book_id_db)
        print("IssueDate:", issue_date)

        return_date = date.today()
        days_kept = (return_date - issue_date).days
        fine = (days_kept - 7) * 10 if days_kept > 7 else 0

        # Damage/loss check
        is_damaged = input("Is the book damaged or lost? (Yes/No): ").strip().lower()
        if is_damaged == "yes":
            book_price = float(input("Enter book price to recover: "))
            total_due = fine + book_price
            print(f"Total amount to be paid: Rs {total_due}")
            payment = float(input("Enter amount received: "))

            if payment < total_due:
                print("Payment insufficient! Cancelling membership...")
                cur.execute("DELETE FROM MembersTable WHERE MemberID = %s", (MemberID,))
                con.commit()
                print("Membership cancelled!")
                return
            
            # Mark book unavailable
            cur.execute("UPDATE books SET Status = 'Not Available' WHERE BookID = %s", (BookID,))

        # Store return in ReturnedBooksTable (no IsBookDamaged column)
        cur.execute("""
            INSERT INTO ReturnedBooksTable (MemberID, BookID, IssueDate, ReturnDate, Fine)
            VALUES (%s, %s, %s, %s, %s)
        """, (mem_id, book_id_db, issue_date, return_date, fine))

        # Remove from IssuedBooksTable
        cur.execute("""
            DELETE FROM IssuedBooksTable
            WHERE BookID = %s AND MemberID = %s
        """, (BookID, MemberID))

        con.commit()

        print("\nBook returned successfully!")
        print("Return Date:", return_date)
        print("Fine: Rs", fine)
        print("Damage Status:", "Yes" if is_damaged == "yes" else "No")

    # -------------------- List Returned Books --------------------
    def ReturnList():
        cur.execute("SELECT * FROM ReturnedBooksTable")
        rs = cur.fetchall()
        if rs:
            for row in rs:
                print(row)
        else:
            print("No returns recorded yet!")

    # -------------------- Menu --------------------
    while True:
        print("\n--- Returns Operations ---")
        print("1. Return Book")
        print("2. List Returned Books")
        print("3. Exit")

        ch = input("Enter your choice: ")

        if ch == '1':
            ReturnBook()
        elif ch == '2':
            ReturnList()
        elif ch == '3':
            print("Exiting Returns Module!")
            break
        else:
            print("Invalid choice!")

except Exception as e:
    print("Error Occurred:", e)

finally:
    try:
        cur.close()
        con.close()
    except:
        pass
    print("Database connection closed!")
