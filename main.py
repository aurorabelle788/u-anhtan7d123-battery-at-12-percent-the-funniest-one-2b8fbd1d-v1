import os

LINE = "I died holding 12% as an emergency fund; your 2 a.m. ex-stalking didn't qualify."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
