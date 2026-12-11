import os

LINE = (
    "4 bone-in chicken thighs, 1 lemon, 6 garlic cloves: start skin-down "
    "in a cold pan, render 12 minutes to mahogany crisp, char lemon halves "
    "in the chicken fat."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
