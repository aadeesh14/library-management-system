def HomePage():
        while True:
            print("\n--- Admin Home Page ---")
            print("1. Modify Books")
            print("2. Modify Membership")
            print("3. Modify Issued Books")
            print("4. Modify Returned Books")
            print("5. Logout")

            choice = input("Enter your choice: ").strip()

            if choice == '1':
                import bookstable
            elif choice == '2':
                import membershiptable
            elif choice == '3':
                import issuedbookstable
            elif choice == '4':
                import returnbookstable
            elif choice == '5':
                print("Logging out...")
                break
            else:
                print("Invalid choice! Please try again.")
