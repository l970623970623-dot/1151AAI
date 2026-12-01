class Student:
    def __init__(self, name):
        self.name = name
        self.scores = []

    def add_score(self, score):
        self.scores.append(score)

    def calculate_average(self):
        if not self.scores:
            return 0.0
        return sum(self.scores) / len(self.scores)


def main():
    name = input().strip()
    n = int(input().strip())
    student = Student(name)

    for _ in range(n):
        line = input().strip()
        if not line:
            continue
        parts = line.split()
        command = parts[0]

        if command == "add" and len(parts) >= 2:
            # 若分數可能為小數，改用 float(parts[1])；若為整數可用 int/float
            score = float(parts[1]) if "." in parts[1] else int(parts[1])
            student.add_score(score)
        elif command == "avg":
            avg = student.calculate_average()
            print(f"{avg:.2f}")


if __name__ == "__main__":
    main()