import os

LINE = (
    "Funny how I 'need more visibility' until you presented my dashboard "
    "at the all-hands, with your name on slide 1 and me introduced as 'the team.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
