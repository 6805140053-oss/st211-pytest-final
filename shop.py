import time


def add(a, b):
    return a + b


def calculate_total(prices):
    return sum(prices)


def apply_discount(total, percentage):
    if percentage < 0 or percentage > 100:
        raise ValueError("Invalid discount percentage")

    return total * (1 - percentage / 100)


def is_valid_quantity(quantity):
    return (
        isinstance(quantity, int)
        and not isinstance(quantity, bool)
        and quantity > 0
    )

def get_timestamp():
    return time.time()


def checkout(cart, payment_gateway, clock=get_timestamp):
    if not cart:
        raise ValueError("Cart is empty")

    total = calculate_total(cart)
    payment_gateway.charge(total)

    return {"total": total, "paid_at": clock()}
