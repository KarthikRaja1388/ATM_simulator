import secrets
import bcrypt

from models.account import Account
from repositories.account_repository import AccountRepository
from utils.input_validation import is_required_empty, is_account_number_valid, is_pin_valid, is_amount_valid, \
    is_valid_transaction_limit


class AccountService:
    def __init__(self):
        self.account_repository = AccountRepository()

    def generate_account_number(self):
        return secrets.randbelow(9000000000) + 1000000000

    def display_account_details(self, account):
        print("================================================")
        print(f"Account Name: {account.holder_name}")
        print(f"Account Number: {account.account_number}")
        print(f"Account Balance: {account.balance}")
        print("================================================")

    def open_new_account(self, holder_name, pin, balance):

        account_number = self.generate_account_number()

        is_empty = is_required_empty(holder_name, pin, balance)
        if is_empty :
            raise ValueError("[EMPTY FIELDS]: Required fields can't be empty.")

        if not holder_name.strip().isalpha():
            raise ValueError("[NAME ERROR]: Name can not have numbers..")

        valid_pin = is_pin_valid(pin)
        if not valid_pin:
            raise ValueError("[INVALID PIN]: PIN must be exactly 4 digits.")

        hashed_pin = bcrypt.hashpw(pin.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

        try:
            balance = float(balance)
        except ValueError as e:
            raise ValueError("[PRICE ERROR]: Invalid price. Must be a decimal or number.")

        account = Account(account_number=account_number, holder_name=holder_name, pin_hash=hashed_pin, balance=balance)
        try:
            created_acc = self.account_repository.create(account)
            return created_acc
        except ValueError as e:
            raise e

    def verify_credentials(self,account_number, entered_pin):
        is_empty = is_required_empty(account_number, entered_pin)
        if is_empty:
            raise ValueError("[EMPTY FIELDS]: Required fields can't be empty.")

        valid_account = is_account_number_valid(account_number)
        if not valid_account:
            raise ValueError("[INVALID ACCOUNT]: Account number must be exactly 10 digits.")

        valid_pin = is_pin_valid(entered_pin)
        if not valid_pin:
            raise ValueError("[INVALID CREDS]: Invalid PIN.")

        account = self.account_repository.get_by_account(account_number)

        if account is None:
            raise ValueError("[INVALID CREDS]: Invalid account number or PIN.")

        if account.is_locked:
            raise ValueError("[ACCOUNT ERROR]: This account is locked.")

        logged_in = bcrypt.checkpw(entered_pin.encode('utf-8'),account.pin_hash.encode('utf-8'))

        if logged_in:
            if account.failed_attempts > 0:
                self.account_repository.reset_failed_attempts(account_number)
            return account

        new_strikes = self.account_repository.increment_failed_attempts(account_number)

        if new_strikes >= 3:
            self.account_repository.lock_account(account_number)
            raise ValueError("[SECURITY LOCKOUT]: Too many failed attempts. This account is now locked.")

        raise ValueError(f"Invalid account number or PIN. Attempts remaining: {3 - new_strikes}")

    def deposit_funds(self, account_number, amount):
        is_empty = is_required_empty(account_number, amount)
        if is_empty:
            raise ValueError("[EMPTY FIELDS]: Required fields can't be empty.")

        valid_amount = is_amount_valid(amount)
        if not valid_amount:
            raise ValueError("[DEPOSIT ERROR]: Amount must be number and greater than zero.")
        amount_to_deposit = float(amount)

        valid_account = is_account_number_valid(account_number)
        if not valid_account:
            raise ValueError("[INVALID ACCOUNT]: Account number must be exactly 10 digits.")

        updated_account = self.account_repository.update_balance(account_number=account_number,
                                                                 amount=amount_to_deposit,action_type="DEPOSIT")

        return updated_account

    def withdraw_funds(self, account_number, amount):
        is_empty = is_required_empty(account_number, amount)
        if is_empty:
            raise ValueError("[EMPTY FIELDS]: Required fields can't be empty.")

        valid_account = is_account_number_valid(account_number)
        if not valid_account:
            raise ValueError("[INVALID ACCOUNT]: Account number must be exactly 10 digits.")

        amount_valid = is_amount_valid(amount)
        if not amount_valid:
            raise ValueError("[INVALID AMOUNT]: Amount must be positive and greater than 0.")
        amount_to_withdraw = float(amount) * -1

        current_balance = self.account_repository.get_by_account(account_number=account_number).balance
        if current_balance < abs(amount_to_withdraw):
            raise ValueError("[ACCOUNT ERROR]: Insufficient funds..")

        valid_transaction_limit = is_valid_transaction_limit(amount=amount_to_withdraw)
        if not valid_transaction_limit:
            raise ValueError("[INVALID AMOUNT]: Transaction amount should be between $10 and $1000.")

        updated_account = self.account_repository.update_balance(account_number=account_number,
                                                                 amount=amount_to_withdraw, action_type="WITHDRAW")

        return updated_account

    def view_transactions(self,account_number):
        transactions = self.account_repository.get_transactions(account_number=account_number)

        print("\n================= TRANSACTION HISTORY =================")
        if not transactions:
            print("                No transactions found.                 ")
        else:
            print(f"{'Date & Time':<23} | {'Type':<12} | {'Amount':<10} | {'Status'}")
            print("-" * 55)
            for tx in transactions:
                print(f"{str(tx.timestamp)[:19]:<23} | {tx.action_type:<12} | ${tx.amount:<9,.2f} | {tx.status}")
            print("=======================================================\n")





