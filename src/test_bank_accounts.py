
import unittest
from bank_accounts import BankAccount, SavingsAccount, CheckingAccount

class TestBankAccounts(unittest.TestCase):
    def test_deposit_withdraw(self):
        acc = BankAccount("Alex")
        acc.deposit(100)
        self.assertEqual(acc.balance, 100)
        acc.withdraw(40)
        self.assertEqual(acc.balance, 60)

    def test_over_withdraw(self):
        acc = BankAccount("Alex", balance=10)
        acc.withdraw(20)
        self.assertEqual(acc.balance, 10)  # unchanged due to insufficient funds

    def test_savings_interest(self):
        sav = SavingsAccount("Sam", balance=1000, interest_rate=0.05)
        sav.apply_interest()
        self.assertAlmostEqual(sav.balance, 1050.0, places=6)

    def test_checking_fee(self):
        chk = CheckingAccount("Casey", balance=50, transaction_fee=1.5)
        chk.withdraw(10)
        self.assertAlmostEqual(chk.balance, 38.5, places=6)  # 50 - (10 + 1.5)

    def test_invalid_inputs(self):
        acc = BankAccount("Taylor")
        acc.deposit(-5)
        acc.withdraw(0)
        self.assertEqual(acc.balance, 0)


if __name__ == "__main__":
    unittest.main()
