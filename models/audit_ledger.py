import datetime
from datetime import timezone


class AuditLedger:

    def __init__(self, account_number, action_type,amount, status, timestamp=datetime.datetime.now()):
        self.account_number=account_number
        self.action_type=action_type
        self.amount= amount
        self.status=status
        self.timestamp=timestamp