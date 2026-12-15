import os

LINE = (
    "Friday deployments are just Russian roulette, except every "
    "chamber is loaded and your weekend is the bullet."
)
LIMIT = 140


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= LIMIT and "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
