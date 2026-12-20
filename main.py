import os

LINE = (
    "Out of office until Monday. Congratulations: your email is #215 in a "
    "queue I call 'January's problem' — mark it urgent and it jumps to the "
    "very front of January's problem."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
