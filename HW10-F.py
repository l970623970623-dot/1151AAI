class Fighter:

    def __init__(self, name: str, hp: int, atk: int):
        self.name = name
        self.hp = hp
        self.atk = atk

    def attack(self, target: "Fighter") -> None:
        target.hp -= self.atk
        print(f"{self.name} attacks {target.name} for {self.atk} damage.")

    def is_alive(self) -> bool:
        return self.hp > 0


def main() -> None:
    name_a, hp_a, atk_a = input().split()
    name_b, hp_b, atk_b = input().split()

    fighter_a = Fighter(name_a, int(hp_a), int(atk_a))
    fighter_b = Fighter(name_b, int(hp_b), int(atk_b))

    while True:
        fighter_a.attack(fighter_b)
        if not fighter_b.is_alive():
            print(f"{fighter_a.name} wins!")
            break

        fighter_b.attack(fighter_a)
        if not fighter_a.is_alive():
            print(f"{fighter_b.name} wins!")
            break


if __name__ == "__main__":
    main()