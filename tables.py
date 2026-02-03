import mysql.connector as mc

try:
    con = mc.connect(host="localhost", user="root", password="aadeesh123", database="LibraryManagement")
    cur = con.cursor()
    
    # -----------------------------------Books Table-------------------------------------------------------------
    def BooksTable():           
        s1 = ("""
        CREATE TABLE IF NOT EXISTS books (
            BookID INT PRIMARY KEY,
            Name VARCHAR(100),
            Author VARCHAR(100),
            Publication VARCHAR(100),
            Price FLOAT,
            Quantity INT
        )
        """)
        cur.execute(s1)
        print("Table 'Books' Created Successfully!")

    # -----------------------------------Members Table-------------------------------------------------------------
    def MembersTable():
        s2 = ("""
        CREATE TABLE IF NOT EXISTS MembersTable (
            MemberID INT PRIMARY KEY,
            MemDate DATE,
            Name VARCHAR(100),
            Gender CHAR(1),
            Address VARCHAR(200),
            Contact VARCHAR(15),
            Occupation VARCHAR(50),
            MemFees FLOAT
        )
        """)
        cur.execute(s2)
        print("Table 'Members' Created Successfully!")

    # -----------------------------------Issued Books Table-------------------------------------------------------------
    def IssuedBooksTable():
        sql = """
        CREATE TABLE IF NOT EXISTS IssuedBooksTable (
            MemberID INT,
            BookID INT,
            IssueDate DATE,
            NumDays INT
        ) 
        """
        cur.execute(sql)
        print("IssuedBooksTable is ready!")
    # -----------------------------------Return Books Table------------------------------------------------------------- 
    def ReturnedBooksTable():
        sql = """
        CREATE TABLE IF NOT EXISTS ReturnedBooksTable (
            ReturnID INT PRIMARY KEY AUTO_INCREMENT,
            MemberID INT,
            BookID INT,
            IssueDate DATE,
            ReturnDate DATE
        )
        """
        cur.execute(sql)
        print("ReturnedBooksTable is ready!")
    # -----------------------------------Login Page-------------------------------------------------------------
    def AdminsTable():
        con = get_connection()
        cur = con.cursor()
        
        sql = """
            CREATE TABLE IF NOT EXISTS AdminsTable (
                AdminID INT PRIMARY KEY AUTO_INCREMENT,
                Username VARCHAR(50) UNIQUE NOT NULL,
                Password VARCHAR(255) NOT NULL
            )
        """
        cur.execute(sql)
        con.commit()
        cur.close()
        con.close()
        print("Table 'AdminsTable' created successfully!")
    

    # -----------------------------------Damaged Books Table------------------------------------------------------------- 
    def DamagedBooksTable():
        s4 = ("""
        CREATE TABLE IF NOT EXISTS DamagedBooksTable (
            DamageID INT PRIMARY KEY,
            BookID INT,
            Description VARCHAR(200),
            DamageDate DATE
        )
        """)
        cur.execute(s4)
        print("Table 'DamagedBooks' Created Successfully!")

    # -----------------------------------Lost Books Table-------------------------------------------------------------
    def LostBooksTable():
        s5 = ("""
        CREATE TABLE IF NOT EXISTS LostBooksTable (
            LostID INT PRIMARY KEY,
            BookID INT,
            LostDate DATE,
            PaidAmount FLOAT
        )
        """)
        cur.execute(s5)
        print("Table 'LostBooks' Created Successfully!")

    # ----------------------------- Call All Table Functions -----------------------------
    BooksTable()
    MembersTable()
    IssuedBooksTable()
    ReturnedBooksTable()
    DamagedBooksTable()
    LostBooksTable()

except Exception as E:
    print("Error Occurred:", E)

finally:
    try:
        cur.close()
        con.close()
    except:
        pass
    print("Database connection closed!")

