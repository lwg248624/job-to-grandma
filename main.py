import os

LINE = (
    "I'm a cloud engineer, Grandma: I keep everyone's photo albums in an "
    "invisible building, and when it rains inside, they call me at 3 a.m."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
