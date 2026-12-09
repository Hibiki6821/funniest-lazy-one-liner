import os

TEXT = "I'm not lazy — I'm in power-saving mode, and unlike my phone, nobody plugs me back in at twenty percent."


def main():
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
