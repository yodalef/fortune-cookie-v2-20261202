# Entry for "Write a 1-Line Fortune Cookie for a Crypto Trader" — a make.fun one-liner.
import os

TEXT = "The candle you watch at 3 AM is not waiting for you; your liquidation price, however, is patient and near."
LIMIT = 160


def entry() -> str:
    text = TEXT.strip()
    assert text, "fortune must not be empty"
    assert len(text) <= LIMIT, "fortune is over the 160 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
