# ModifyMembershipTable.py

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

# -------------------- Add Member --------------------
def AddMember():
    con = get_connection(); cur = con.cursor()
    try:
        name = input("Enter Member Name: ").strip()
        gender = input("Enter Gender (M/F/O): ").strip().upper()
        address = input("Enter Address: ").strip()
        contact = input("Enter Contact Number: ").strip()
        occupation = input("Enter Occupation: ").strip()

        mem_date = date.today()
        mem_fees = 2000.0  # flat fee

        sql = """
            INSERT INTO MembersTable (MemDate, Name, Gender, Address, Contact, Occupation, MemFees)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        cur.execute(sql, (mem_date, name, gender, address, contact, occupation, mem_fees))
        con.commit()
        print("✅ Member Added Successfully!")
        print("Membership Date:", mem_date)
    except mc.Error as err:
        print(f"❌ Error: {err}")
    finally:
        cur.close(); con.close()

# -------------------- Delete Member --------------------
def DeleteMember():
    con = get_connection(); cur = con.cursor()
    try:
        mem_id = int(input("Enter Member ID to Delete: ").strip())
        cur.execute("DELETE FROM MembersTable WHERE MemberID = %s", (mem_id,))
        con.commit()
        if cur.rowcount > 0:
            print("✅ Member deleted successfully!")
        else:
            print("⚠ No matching Member ID found!")
    except mc.Error as err:
        print(f"❌ Error: {err}")
    finally:
        cur.close(); con.close()

# -------------------- Update Member --------------------
def UpdateMember():
    con = get_connection(); cur = con.cursor()
    try:
        mem_id = int(input("Enter Member ID to Update: ").strip())
        choice = input("Which Field To Update? (Name(N)/Gender(G)/Address(A)/Contact(C)/Occupation(O)): ").strip().lower()

        field_map = {
            'n': 'Name',
            'g': 'Gender',
            'a': 'Address',
            'c': 'Contact',
            'o': 'Occupation',
            'name': 'Name',
            'gender': 'Gender',
            'address': 'Address',
            'contact': 'Contact',
            'occupation': 'Occupation'
        }

        if choice not in field_map:
            print("⚠ Invalid Choice!")
            return

        field = field_map[choice]
        new_value = input("Enter New Value for " + field + ": ").strip()

        sql = f"UPDATE MembersTable SET {field} = %s WHERE MemberID = %s"
        cur.execute(sql, (new_value, mem_id))
        con.commit()

        if cur.rowcount > 0:
            print("✅ Member updated successfully!")
        else:
            print("⚠ No matching Member ID found!")
    except mc.Error as err:
        print(f"❌ Error: {err}")
    finally:
        cur.close(); con.close()

# -------------------- Search Member --------------------
def SearchMember():
    con = get_connection(); cur = con.cursor()
    try:
        mem_id = int(input("Enter Member ID to Search: ").strip())
        cur.execute("SELECT * FROM MembersTable WHERE MemberID = %s", (mem_id,))
        rows = cur.fetchall()
        if rows:
            for r in rows:
                print(r)
        else:
            print("⚠ Member not found!")
    except mc.Error as err:
        print(f"❌ Error: {err}")
    finally:
        cur.close(); con.close()

# -------------------- List All Members --------------------
def ListAllMembers():
    con = get_connection(); cur = con.cursor()
    try:
        cur.execute("SELECT * FROM MembersTable")
        rows = cur.fetchall()
        if rows:
            for r in rows:
                print(r)
        else:
            print("⚠ No members found!")
    except mc.Error as err:
        print(f"❌ Error: {err}")
    finally:
        con.close()

# -------------------- Entry Point for Home Page --------------------
while True:
        print("\n--- Membership Table Operations ---")
        print("1. Add Member")
        print("2. Delete Member")
        print("3. Update Member")
        print("4. Search Member by ID")
        print("5. List All Members")
        print("6. Back to Home Page")

        choice = input("Enter your choice: ").strip()

        if choice == '1':
            AddMember()
        elif choice == '2':
            DeleteMember()
        elif choice == '3':
            UpdateMember()
        elif choice == '4':
            SearchMember()
        elif choice == '5':
            ListAllMembers()
        elif choice == '6':
            print("🔙 Returning to Home Page...")
            break
        else:
            print("⚠ Invalid choice!")
