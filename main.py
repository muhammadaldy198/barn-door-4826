import os

LINE = (
    "Meet One Inch Short, Santa's backup reindeer: marked on the "
    "barn door since 1939, under Rudolph's line."
)


def main():
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
