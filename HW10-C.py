class Account:
    def __init__(self, account_number: str, balance: int):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount: int) -> None:
        self.balance += amount

    def withdraw(self, amount: int) -> bool:
        if self.balance >= amount:
            self.balance -= amount
            return True
        return False

    def check_balance(self) -> int:
        return self.balance


def main() -> None:
    first_line = input().split()
    account_number = first_line[0]
    initial_balance = int(first_line[1])

    account = Account(account_number, initial_balance)

    n = int(input().strip())
    for _ in range(n):
        parts = input().split()
        command = parts[0]
        amount = int(parts[1])

        if command == "deposit":
            account.deposit(amount)
        elif command == "withdraw":
            if account.withdraw(amount):
                print("Success")
            else:
                print("Insufficient funds")

    print(f"Final Balance: {account.check_balance()}")


if __name__ == "__main__":
    main()