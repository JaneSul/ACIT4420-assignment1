from dataclasses import dataclass, field
from typing import Union

Number = Union[int, float]

@dataclass
class BankAccount:
    """Base bank account with common functionality."""
    account_holder: str
    balance: float = field(default=0.0)

    def deposit(self, amount: Number) -> None:
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += float(amount)

    def _has_funds(self, amount: float) -> bool:
        return self.balance >= amount

    def withdraw(self, amount: Number) -> None:
        """Withdraw amount if funds are sufficient, else print a message."""
        amt = float(amount)
        if amt <= 0:
            print("Withdrawal amount must be positive.")
            return
        if not self._has_funds(amt):
            print("Insufficient funds.")
            return
        self.balance -= amt

    def account_info(self) -> str:
        return f"Account Holder: {self.account_holder}, Balance: {self.balance:.2f}"


@dataclass
class SavingsAccount(BankAccount):
    """Savings account that can apply interest to its balance."""
    interest_rate: float = field(default=0.02)  # 2% annually as decimal

    def apply_interest(self) -> None:
        """Apply interest to the current balance."""
        if self.balance <= 0:
            return
        self.balance *= (1.0 + self.interest_rate)


@dataclass
class CheckingAccount(BankAccount):
    """Checking account with a per-withdrawal transaction fee."""
    transaction_fee: float = field(default=1.0)  # $1 fee

    def withdraw(self, amount: Number) -> None:
        """Override: withdraw plus a transaction fee if funds are sufficient."""
        amt = float(amount)
        if amt <= 0:
            print("Withdrawal amount must be positive.")
            return

        total = amt + self.transaction_fee
        if not self._has_funds(total):
            print("Insufficient funds.")
            return
        self.balance -= total
