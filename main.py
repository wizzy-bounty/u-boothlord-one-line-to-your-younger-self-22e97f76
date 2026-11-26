import os

TEXT = "Mom's stories repeat because she's running out of new ones with you in them — sit down."


def output_dir():
    path = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(path, exist_ok=True)
    return path


def output_path():
    return os.path.join(output_dir(), "entry.txt")


def main():
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
