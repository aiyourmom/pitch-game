import os

TEXT = "Plague Doctor: your patients pay in secrets, and every cure costs you one of your own memories. Heal the town, forget yourself."

def main():
    # Gate self-check: one line, 1-140 chars, UTF-8, not whitespace-only.
    assert 1 <= len(TEXT) <= 140, "text outside 1-140 char gate"
    assert TEXT == TEXT.strip() and "\n" not in TEXT, "text must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
