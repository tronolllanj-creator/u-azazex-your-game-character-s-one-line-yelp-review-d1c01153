import os

LINE = "He bought Clown Armor. Two star review. My dignity is in the loot box. I haven't told my father, but the dungeon floor has seen it all and it is judging me.\n"


def _validate(s):
    """Ensure s is a single non-blank line of at most 199 UTF-8 characters."""
    if not s or s.isspace():
        raise ValueError("line must not be empty or only whitespace")
    if s.count("\n") != 1:
        raise ValueError("must be exactly one line ending with a single new line")
    body = s[:-1]
    if "\n" in body:
        raise ValueError("must be exactly one line")
    if not body.strip():
        raise ValueError("body must not be only whitespace")
    if len(s) < 1 or len(s) > 199:
        raise ValueError("total length must be between 1 and 199 chars")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    _validate(LINE)
    os.makedirs(out_dir, exist_ok=True)
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open(os.path.join("/output", "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE)
        except Exception:
            pass
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return path


def __main__():
    p = main()
    print(f"199-char gate: {len(p)}/199 | {p}")
    print(len(LINE))


if __name__ == "__main__":
    __main__()