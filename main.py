import os

LINE = (
    "4 chicken thighs, 1 lemon, 6 garlic cloves: cold-pan skin-down, "
    "12 min to mahogany crisp; char lemon halves and smashed garlic in fat, "
    "squeeze over crisp skin."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
