def is_required_empty(*args):
    required_fields = [*args]
    if not all(required_fields):
        return True
    return False

def is_account_number_valid(account_number):
    if account_number.isdigit() and len(account_number) != 10:
        return False
    return True

def is_pin_valid(pin):
    if pin.isdigit() and len(pin) != 4:
        return False
    return True

def is_amount_valid(amount):
    try:
        parsed_amount = float(amount)
        if parsed_amount <= 0:
            return False
        return True
    except ValueError:
        raise False



def is_valid_transaction_limit(amount):
    parsed_amount = abs(float(amount))

    if parsed_amount < 10 or parsed_amount > 1000:
        return False
    return True