import os

TEXT = "In 2027 rent eats 70% of a paycheck, the food-bank queue wraps past the closed bank, and a dad says: 'Dinner is whatever's left.'"


def main():
    assert 1 <= len(TEXT) <= 140, "entry must be 1-140 chars"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
