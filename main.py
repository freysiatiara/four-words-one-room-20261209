import os

ENTRY = (
    'I was giving the eulogy. '
    '"He\'d have loved this turnout \u2014 more of you than ever '
    'visited him. Sorry. That came out\u2014"'
)


def output_path():
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    folder = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        return os.path.join(folder, "entry.txt")
    return "/output/entry.txt"


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY, "read-back mismatch"
    assert 1 <= len(written) <= 140 and written.strip()


if __name__ == "__main__":
    main()
