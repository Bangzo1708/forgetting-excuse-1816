import os

LINE = (
    "I didn't forget our plans — I remembered the version you cancelled "
    "in my dream last night, where you said 'no rush,' so I obediently "
    "took all the time in the world."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
