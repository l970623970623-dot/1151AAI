class Item:
    def __init__(self, name: str, price: int):
        self.name = name
        self.price = price


class ShoppingCart:
    def __init__(self):
        self.items: list[Item] = []

    def add_item(self, item: Item) -> None:
        self.items.append(item)

    def remove_item(self, item_name: str) -> None:
        for i, item in enumerate(self.items):
            if item.name == item_name:
                self.items.pop(i)
                break

    def get_total(self) -> int:
        return sum(item.price for item in self.items)


def main() -> None:
    n = int(input().strip())
    cart = ShoppingCart()

    for _ in range(n):
        parts = input().strip().split()
        if not parts:
            continue

        command = parts[0]
        if command == "add" and len(parts) >= 3:
            name = parts[1]
            price = int(parts[2])
            cart.add_item(Item(name, price))
        elif command == "remove" and len(parts) >= 2:
            item_name = parts[1]
            cart.remove_item(item_name)
        elif command == "total":
            print(f"Total: {cart.get_total()}")


if __name__ == "__main__":
    main()