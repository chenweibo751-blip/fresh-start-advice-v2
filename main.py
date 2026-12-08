import os

LINE = "No need to rebuild everything today: shower, eat, step outside, and keep one small promise before noon."


def main():
    # Write the single line of fresh-start advice for the judge.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
