import os

ENTRY = "Sweetie, the TV speaks Spanish. Bring soup, and don't tell your mother I learned three words and ordered a telenovela."
MAX_CHARS = 120  # the gate accepts 1..120 characters


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY.strip())


if __name__ == "__main__":
    main()
