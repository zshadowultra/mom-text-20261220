from pathlib import Path

ENTRY = "Hi sweetheart I found voice typing no Harold ask if he's eating enough before you mention the $600 bail money"

assert 1 <= len(ENTRY) <= 120

if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
