import os

# Final line: the purchase itself is the confession.
LINE = (
    "My resolution was to stop buying books I'll never finish, "
    "so at 12:06 a.m. I bought three on discipline \u2014 all still in shrink-wrap."
)


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
