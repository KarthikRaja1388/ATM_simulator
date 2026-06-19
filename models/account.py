from gc import is_finalized


class Account:

    def __init__(self, account_number:int, holder_name:str, pin_hash:str,balance:float,is_locked:bool=False, failed_attempts:int=0):
        self.account_number = account_number
        self.holder_name = holder_name
        self.pin_hash = pin_hash
        self.balance = balance
        self.is_locked = is_locked
        self.failed_attempts = failed_attempts

    def __str__(self):
        return f"Account: [{self.account_number} | Account holder: {self.holder_name} | Balance: $[{self.balance}] | Status: [{'Active' if self.is_locked else 'Locked' }"