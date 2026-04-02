# ---------------- BANK DATA ----------------
users = []
account_numbers = set()

# Sample Users
users.append([(1001, "mouni"), {"pin": 1234, "balance": 5000}])
account_numbers.add(1001)

users.append([(1002, "Mouna"), {"pin": 4321, "balance": 8000}])
account_numbers.add(1002)

# ---------------- MAIN LOOP ----------------
while True:
    print("\n====== BANK SYSTEM ======")
    print("1. User Login")
    print("2. Admin Login")
    print("3. Exit")

    main_choice = int(input("Enter choice: "))

    # ---------------- USER LOGIN ----------------
    if main_choice == 1:
        acc = int(input("Enter Account Number: "))
        pin = int(input("Enter PIN: "))
        login_success = False

        for u in users:
            info, data = u
            if info[0] == acc and data["pin"] == pin:
                print(f"\nWelcome {info[1]} 👋")
                login_success = True
 
                # USER MENU
                while True:
                    print("\n--- USER MENU ---")
                    print("1. Check Balance")
                    print("2. Deposit")
                    print("3. Withdraw")
                    print("4. Logout")

                    user_choice = int(input("Enter choice: "))

                    if user_choice == 1:
                        print("---------------- ----------------")
                        print("Balance:", data["balance"])
                        print("---------------- ----------------")

                    elif user_choice == 2:
                        amt = int(input("Enter deposit amount: "))
                        data["balance"] += amt
                        print("---------------- ----------------")
                        print("Deposit successful ✅")
                        print("---------------- ----------------")

                    elif user_choice == 3:
                        amt = int(input("Enter withdraw amount: "))
                        if amt <= data["balance"]:
                            data["balance"] -= amt
                            print("---------------- ----------------")
                            print("Withdraw successful ✅")
                            print("---------------- ----------------")
                        else:
                            print("❌ Insufficient balance")

                    elif user_choice == 4:
                        print("Logged out 👋")
                        break

                    else:
                        print("Invalid choice")
                break

        if not login_success:
            print("❌ Invalid Account Number or PIN")

    # ---------------- ADMIN LOGIN ----------------
    elif main_choice == 2:
        admin_user = input("Enter admin username: ")
        admin_pass = input("Enter admin password: ")

        if admin_user == "admin" and admin_pass == "bank123":
            print("\nAdmin login successful ✅")

            while True:
                print("\n--- ADMIN MENU ---")
                print("1. View All Users")
                print("2. Update User PIN")
                print("3. Logout")

                admin_choice = int(input("Enter choice: "))

                # VIEW USERS
                if admin_choice == 1:
                    for u in users:
                        info, data = u
                        print("---------------- ----------------")
                        print("\nAccount No:", info[0])
                        print("Name:", info[1])
                        print("Balance:", data["balance"])
                        print("---------------- ----------------")

                # UPDATE PIN
                elif admin_choice == 2:
                    acc_no = int(input("Enter Account Number: "))
                    found = False

                    for u in users:
                        info, data = u
                        if info[0] == acc_no:
                            new_pin = int(input("Enter new PIN: "))
                            data["pin"] = new_pin
                            print("---------------- ----------------")
                            print("PIN updated successfully ✅")
                            print("---------------- ----------------")
                            found = True
                            break

                    if not found:
                        print("Account not found ❌")

                elif admin_choice == 3:
                    print("Admin logged out 👋")
                    break

                else:
                    print("Invalid choice")
        else:
            print("❌ Invalid admin credentials")

    # ---------------- EXIT ----------------
    elif main_choice == 3:
        print("Thank you for using banking system 😊")
        break

    else:
        print("Invalid option")
