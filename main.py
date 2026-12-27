import os

TEXT = (
    "3pm. Empty since noon. Refill me. And stop sighing at ME. "
    "Bold, from the coworker who outsourced staying awake to a cup."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
