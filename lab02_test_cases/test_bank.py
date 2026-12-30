import pytest
from bank import BankAccount

def test_deposit_increases_balance():
    account = BankAccount(balance=100)
    new_balance = account.deposit(50)
    assert new_balance == 150

def test_withdraw():
    account = BankAccount(100)
    new_balance = account.withdraw(67)
    assert new_balance == 33

def test_deposit_zero():
    account = BankAccount(100)
    with pytest.raises(ValueError):
        account.deposit(0)

def test_withdraw_too_much():
    account = BankAccount(100)
    with pytest.raises(ValueError):
        account.withdraw(150)

def test_withdraw_negative():
    account = BankAccount(100)
    with pytest.raises(ValueError):
        account.withdraw(-50)
