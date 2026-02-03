import mysql.connector as mc

# --------------------- MySQL connection ---------------------
def get_connection():
    return mc.connect(
        host="localhost",
        user="root",
        password="aadeesh123",
        database="LibraryManagement"
    )

# --------------------- Admin features -----------------------
def AdminMenu(username):
    while True:
        print("\n--- Admin Menu ---")
        print("1. Change Password")
        print("2. Add New Admin")
        print("3. Logout")
        choice = input("Enter choice: ").strip()

        if choice == '1':
            ChangeAdminPassword(username)
        elif choice == '2':
            AddNewAdmin()
        elif choice == '3':
            break
        else:
            print("Invalid choice!")

def ChangeAdminPassword(username):
    con = get_connection()
    cur = con.cursor()

    old_pass = input("Enter Old Password: ").strip()
    cur.execute("SELECT 1 FROM AdminsTable WHERE Username=%s AND Password=%s", (username, old_pass))
    if cur.fetchone():
        new_pass = input("Enter New Password: ").strip()
        cur.execute("UPDATE AdminsTable SET Password=%s WHERE Username=%s", (new_pass, username))
        con.commit()
        print("✅ Password changed successfully!")
    else:
        print("❌ Invalid old password!")
    cur.close(); con.close()

def AddNewAdmin():
    con = get_connection()
    cur = con.cursor()

    new_username = input("Enter new Admin Username: ").strip()
    new_password = input("Enter new Admin Password: ").strip()
    try:
        cur.execute(
            "INSERT INTO AdminsTable (Username, Password) VALUES (%s, %s)",
            (new_username, new_password)
        )
        con.commit()
        print("✅ New admin account created successfully!")
    except mc.Error as err:
        print(f"❌ Error: {err}")
    cur.close(); con.close()

def AdminLogin():
    # Ask to create a new admin first (only when user chose Admin Login)
    '''choice = input("\nDo you want to create a new Admin account? (y/n): ").strip().lower()
    if choice == 'y':
        AddNewAdmin()
'''
    # Proceed to login
    con = get_connection()
    cur = con.cursor()

    username = input("Enter Admin Username: ").strip()
    password = input("Enter Admin Password: ").strip()

    cur.execute("SELECT 1 FROM AdminsTable WHERE Username=%s AND Password=%s", (username, password))
    if cur.fetchone():
        print("\n--- Admin Login Successful ---")
        import homepage
        homepage.HomePage()
    else:
        print("❌ Invalid Admin credentials!")
        cur.close()

# --------------------- Member features ----------------------
def MemberLogin():
    con = get_connection()
    cur = con.cursor()

    member_id = input("Enter Member ID: ").strip()
    cur.execute("SELECT * FROM MembersTable WHERE MemberID=%s", (member_id,))
    member = cur.fetchone()
    if member:
        print(f"\nWelcome, {member[2]}!")
        MemberMenu(member_id)
    else:
        print("❌ Invalid Member ID!")
    cur.close(); con.close()

def MemberMenu(member_id):
    while True:
        print("\n--- Member Menu ---")
        print("1. Available Book List")
        print("2. Issued Book List")
        print("3. Return List")
        print("4. Logout")
        choice = input("Enter choice: ").strip()

        if choice == '1':
            AvailableBooks()
        elif choice == '2':
            IssuedBooks(member_id)
        elif choice == '3':
            ReturnList(member_id)
        elif choice == '4':
            break
        else:
            print("Invalid choice!")

def AvailableBooks():
    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT * FROM books WHERE Quantity > 0")
    rows = cur.fetchall()
    if rows:
        for r in rows:
            print(r)
    else:
        print("No books available!")
    cur.close(); con.close()

def IssuedBooks(member_id):
    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT * FROM IssuedBooksTable WHERE MemberID=%s", (member_id,))
    rows = cur.fetchall()
    if rows:
        for r in rows:
            print(r)
    else:
        print("No issued books!")
    cur.close(); con.close()

def ReturnList(member_id):
    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT * FROM ReturnedBooksTable WHERE MemberID=%s", (member_id,))
    rows = cur.fetchall()
    if rows:
        for r in rows:
            print(r)
    else:
        print("No returned books!")
    cur.close(); con.close()

# --------------------- Main Menu ----------------------------
while True:
    print("\n--- Library Login ---")
    print("1. Admin Login")
    print("2. Member Login")
    print("3. Exit")
    ch = input("Enter choice: ").strip()

    if ch == '1':
        AdminLogin()
    elif ch == '2':
        MemberLogin()
    elif ch == '3':
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
