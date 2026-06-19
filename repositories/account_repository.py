import psycopg

from database.db import get_connection
from models.account import Account
from models.audit_ledger import AuditLedger


class AccountRepository:

    def create(self, account:Account):
        try:
            with get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute("""
                        INSERT INTO accounts (account_number,holder_name,pin_hash,balance)
                        VALUES(%s,%s,%s,%s)
                        RETURNING account_number,holder_name,pin_hash, balance, is_locked, failed_attempts""",
                                (account.account_number, account.holder_name, account.pin_hash, account.balance)
                        )
                    row = cursor.fetchone()
                    if row is None:
                        return None
                    return Account(
                        account_number=row[0],
                        holder_name=row[1],
                        pin_hash = row[2],
                        balance = float(row[3]),
                        is_locked=row[4],
                        failed_attempts=row[5]
                    )
        except psycopg.OperationalError as e:
            print(f"Database connection lost. Details: {e}")
            raise ConnectionError("Database server is currently unreachable.")
        except psycopg.DataError as e:
            print(f"Schema constraint mismatch. Details: {e}")
            raise ValueError("Data format violates column constraints.")

    def get_by_account(self, account_number):
        try:
            with get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute("""
                        SELECT account_number,holder_name, pin_hash, balance, is_locked, failed_attempts FROM accounts where account_number= %s""",
                                   (account_number,)
                        )
                    row = cursor.fetchone()
                if row is None:
                    return None

                account = Account(
                    account_number=row[0],
                    holder_name=row[1],
                    pin_hash=row[2],
                    balance=row[3],
                    is_locked=row[4],
                    failed_attempts=row[5]
                )
                return account

        except psycopg.OperationalError as e:
            print(f"Database connection lost. Details: {e}")
            raise ConnectionError("Database server is currently unreachable.")
        except psycopg.DataError as e:
            print(f"Schema constraint mismatch. Details: {e}")
            raise ValueError("Data format violates column constraints.")

    def update_balance(self, account_number,action_type, amount=0):
        try:
            with get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute("""
                        UPDATE accounts SET balance = balance + %s where account_number= %s
                        RETURNING account_number,holder_name, pin_hash, balance, is_locked,failed_attempts""",
                                   (amount,account_number,)
                        )
                    row = cursor.fetchone()
                    if row is None:
                        return None

                    cursor.execute("""
                            INSERT INTO audit_ledger (account_number, action_type, amount, status)
                                VALUES (%s, %s, %s, %s)""",
                        (account_number, action_type, amount, "SUCCESS"))

                account = Account(
                    account_number=row[0],
                    holder_name=row[1],
                    pin_hash=row[2],
                    balance=row[3],
                    is_locked=row[4],
                    failed_attempts=row[5]
                )
                return account

        except psycopg.OperationalError as e:
            print(f"Database connection lost. Details: {e}")
            raise ConnectionError("Database server is currently unreachable.")
        except psycopg.DataError as e:
            print(f"Schema constraint mismatch. Details: {e}")
            raise ValueError("Data format violates column constraints.")


    def increment_failed_attempts(self,account_number):
        try:
            with get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute("""
                        UPDATE accounts SET failed_attempts = failed_attempts+1 WHERE account_number=%s
                        RETURNING failed_attempts""",
                                   (account_number,))
                    row = cursor.fetchone()

                    if row is None:
                        return None
                    return row[0]
        except psycopg.OperationalError as e:
            print(f"Database connection lost. Details: {e}")
            raise ConnectionError("Database server is currently unreachable.")
        except psycopg.DataError as e:
            print(f"Schema constraint mismatch. Details: {e}")
            raise ValueError("Data format violates column constraints.")

    def reset_failed_attempts(self,account_number):
        try:
            with get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute("""
                               UPDATE accounts SET failed_attempts = 0 WHERE account_number=%s
                               RETURNING failed_attempts""",
                                   (account_number,))
                    row = cursor.fetchone()

                    if row is None:
                        return None
                    return row[0]
        except psycopg.OperationalError as e:
            print(f"Database connection lost. Details: {e}")
            raise ConnectionError("Database server is currently unreachable.")
        except psycopg.DataError as e:
            print(f"Schema constraint mismatch. Details: {e}")
            raise ValueError("Data format violates column constraints.")

    def lock_account(self,account_number):
        try:
            with get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute("""
                               UPDATE accounts SET is_locked = true WHERE account_number=%s
                               RETURNING is_locked""",
                                   (account_number,))
                    row = cursor.fetchone()

                    if row is None:
                        return None
                    return row[0]
        except psycopg.OperationalError as e:
            print(f"Database connection lost. Details: {e}")
            raise ConnectionError("Database server is currently unreachable.")
        except psycopg.DataError as e:
            print(f"Schema constraint mismatch. Details: {e}")
            raise ValueError("Data format violates column constraints.")

    def get_transactions(self,account_number):
        try:
            with get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute("""
                               SELECT account_number,action_type, amount, status, timestamp FROM audit_ledger where account_number= %s""",
                                   (account_number,)
                                   )
                    rows = cursor.fetchall()
                result_set = []
                for row in rows:
                    result_set.append(AuditLedger(
                        account_number=row[0],
                        action_type=row[1],
                        amount=row[2],
                        status=row[3],
                        timestamp=row[4]
                    ))
                return result_set
        except psycopg.OperationalError as e:
            print(f"Database connection lost. Details: {e}")
            raise ConnectionError("Database server is currently unreachable.")
        except psycopg.DataError as e:
            print(f"Schema constraint mismatch. Details: {e}")
            raise ValueError("Data format violates column constraints.")