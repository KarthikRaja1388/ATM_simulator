from services.account_service import AccountService


def startapp():
    account_service = AccountService()

    while True:
        print("1. Add account")
        print("2. Login to account")
        print("5. Exit")

        user_choice = input("What would you like to do? select an option from 1 and 5: ")
        if user_choice == "1":
            while True:
                try:
                    holder_name = input("Enter account holder's full name: ")
                    raw_pin = input("Enter a 4 digit PIN number: ")
                    initial_deposit = input("Enter deposit amount: ")

                    created_account = account_service.open_new_account(holder_name=holder_name,pin=raw_pin, balance=initial_deposit)
                    print(f"Account created successfully. Account number: {created_account.account_number}")
                    break
                except ConnectionError as e:
                    print(f"{e}")
                except ValueError as e:
                    print(f"{e}")
                except Exception as e:
                    print(f"Unexpected error occurred: {e}")
                    break
        if user_choice == "2":
            while True:
                try:

                    account_number = input("Enter your account number: ").strip()
                    user_pin = input("Enter your 4 digit PIN: ").strip()

                    verified_account = account_service.verify_credentials(account_number, user_pin)

                    if verified_account:
                        account_service.display_account_details(verified_account)

                        while True:

                            print("1. Deposit amount")
                            print("2. Withdraw amount")
                            print("3. View Transactions")
                            print("4. Logout")

                            logged_in_user_choice = input("What would you like to do? Choose from 1 to 4: ").strip()

                            if logged_in_user_choice == "1":
                                try:
                                    amount = input("Enter the amount to deposit: ").strip()
                                    account = account_service.deposit_funds(account_number=account_number, amount=amount)

                                    if account:
                                        account_service.display_account_details(account)
                                        print(f"Amount: ${amount} deposited successfully!")
                                except ValueError as e:
                                    print(f"{e}")
                            if logged_in_user_choice == "2":
                                try:
                                    amount = input("Enter the amount to withdraw: ").strip()
                                    account = account_service.withdraw_funds(account_number=account_number,
                                                                            amount=amount)

                                    if account:
                                        account_service.display_account_details(account)
                                        print(f"Amount: ${amount} withdrawn successfully!")
                                except ValueError as e:
                                    print(f"{e}")
                            if logged_in_user_choice == "3":
                                account_service.view_transactions(account_number=account_number)
                            if logged_in_user_choice == "4":
                                print("Logged out successfully")
                                logged_in = False
                                break
                        if not logged_in:
                            break

                except ValueError as e:
                    print(f"{e}")
                except ConnectionError as e:
                    print(f"{e}")
                    break
                except Exception as e:
                    print(f"Unexpected error occurred: {e}")
                    break
        if user_choice == "5":
            break
