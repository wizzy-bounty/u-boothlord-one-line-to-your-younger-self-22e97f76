import os

TEXT = "Mom's stories repeat because she's running out of new ones with you in them — sit down."


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
