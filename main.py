"""Ayam Geprek entry: writes one Indonesian recipe to /output/entry.txt."""
import os

ENTRY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def load_recipe():
    with open(ENTRY_FILE, encoding="utf-8") as f:
        text = f.read()
    return text


def validate(text):
    assert text.strip(), "recipe must not be only whitespace"
    assert 1 <= len(text) <= 1000, f"recipe must be 1-1000 chars, got {len(text)}"
    assert text == text.strip(), "recipe must not have leading/trailing whitespace"
    assert text.count("Ayam Geprek") >= 1, "recipe must name its dish"
    # a real recipe carries amounts: at least one number and one unit
    assert any(ch.isdigit() for ch in text), "recipe must include amounts"
    assert any(u in text for u in (" g ", " tbsp", " tsp", " ml ", "°C")), \
        "recipe must include measurement units"
    assert "TODO" not in text and "XXX" not in text, "recipe must be finished text"


def main():
    recipe = load_recipe()
    validate(recipe)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(recipe)
    os.chmod(path, 0o644)
    # read-back verification: the file must round-trip exactly
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == recipe, "read-back mismatch"
    validate(back)
    print(f"wrote {len(recipe)} chars to entry.txt (verified)")


if __name__ == "__main__":
    main()
