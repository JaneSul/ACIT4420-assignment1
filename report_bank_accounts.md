
# Banking System with Inheritance — Design Notes

## Overview
Implementing a small banking system using a **base class** (`BankAccount`) and two **derived classes** (`SavingsAccount`, `CheckingAccount`). Inheritance centralizes shared behavior (deposits, withdrawals, balance tracking, and account info), while **method overriding** customizes behavior where needed (checking withdrawal fee). This avoids code duplication and improves maintainability.

## Class Design
### Base Class: `BankAccount`
- **Attributes**
  - `account_holder: str`
  - `balance: float = 0.0`
- **Methods**
  - `deposit(amount)`: Validates positive amount, adds to balance.
  - `withdraw(amount)`: Validates positive amount; subtracts if sufficient funds, else prints *"Insufficient funds."*
  - `account_info()`: Returns a formatted string with holder and balance.
- **Helper**
  - `_has_funds(amount)`: Encapsulates the balance check; aids reuse in subclasses.

Design choice: Putting validation and common operations in `BankAccount` reduces repetition. Subclasses can call or reuse these facilities.

### Derived Class: `SavingsAccount(BankAccount)`
- **Attributes**
  - `interest_rate: float = 0.02` (2% as a decimal)
- **Methods**
  - `apply_interest()`: Multiplies balance by `(1 + interest_rate)` if balance is positive.

**Rationale:** Interest application is specific to savings; other accounts don’t need this method. Keeping it here respects **single-responsibility** and avoids cluttering the base class.

### Derived Class: `CheckingAccount(BankAccount)`
- **Attributes**
  - `transaction_fee: float = 1.0`
- **Methods**
  - `withdraw(amount)`: **Overrides** base `withdraw` to deduct `amount + transaction_fee` iff funds are sufficient; otherwise prints *"Insufficient funds."*

**Overriding details:** Instead of copying the entire base method, we:
1. Compute the **total** cost (`amount + fee`).
2. Reuse `_has_funds(total)` from the base class for the sufficiency check.
3. Subtract the total from balance.

This keeps the logic concise and leverages shared validation while specializing behavior.

## Debugging & Correctness Checks
- **Insufficient funds:** Both base and checking accounts refuse withdrawals if funds are insufficient (checking considers the fee).
- **Invalid inputs:** Deposits and withdrawals must be positive; otherwise a helpful message is printed and state remains unchanged.
- **Interest:** Savings applies interest only to positive balances to avoid edge-case confusion (e.g., negative balance growth).

## Optimizations & Design Decisions
- **Avoided redundancy:** Shared validation (`_has_funds`) and `deposit` live in the base class. Subclasses inherit `account_info` and `deposit` without duplication.
- **Clear override for fees:** `CheckingAccount.withdraw` computes a total and performs a single balance mutation, keeping it easy to test and reason about.
- **Type hints & dataclasses:** Improve readability, reduce boilerplate, and help static analysis.
- **Small surface area:** Only savings has interest; only checking has fees. The base class remains generic and reusable.

## Example Test Cases
1. **Deposit/Withdraw (Base):** deposit 100, withdraw 50 → balance 50.
2. **Over-withdraw (Base):** balance 10, withdraw 20 → prints *"Insufficient funds."* and balance unchanged.
3. **Savings Interest:** balance 1000, interest 5% → 1050 after `apply_interest()`.
4. **Checking Fee:** balance 50, fee 1.5, withdraw 10 → final balance 38.5.
5. **Invalid Inputs:** negative deposit or non-positive withdrawal → prints message; no state change.


## Pros of using classes in this case:
#### Benefit: Account data stays with account behavior
#### Real-world advantage: Prevents accidental manipulation of balance outside proper methods


## How to Run
- Use `bank_accounts.py` as the library.
- Run unit tests:
  ```bash
  python -m unittest test_bank_accounts.py
  ```

