import os

PARTS = [
    "Book club, eight of us, ",
    "nobody past chapter four. ",
    "'The vicar did it. ",
    "Sorry, I thought you'd all finished—'",
]


def entry_text():
    return "".join(PARTS)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    text = entry_text()
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
