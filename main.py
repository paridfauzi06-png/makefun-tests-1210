import os

TEXT = "I didn't run the tests, but I read the code very confidently \u2014 which is basically a test suite with better PR."

def main():
    # Gate: one-line reply, 1-140 chars; also enforce a single line.
    assert "\n" not in TEXT
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert TEXT.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
