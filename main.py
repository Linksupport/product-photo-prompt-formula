import os

ENTRY = """REUSABLE FILL-IN FORMULA — replace each bracket, paste as one prompt:
PRODUCT: [item + material/finish]
LIGHTING: [key light + direction] + [fill source]
BACKGROUND: [surface + seamless backdrop color]
CAMERA: [angle] as if [lens]
PROPS: [1-2 styling objects or "none"]
STYLE: [look + true-to-life color + shadow handling]
NEGATIVE: hands, text, logos, glare, clutter

FILLED — frosted-glass perfume bottle, soft-touch finish; large softbox upper left + white bounce card right; pale marble, blush seamless paper; 3/4 eye level as if 85mm; no props; luxury e-commerce, crisp focus, soft contact shadow."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, f"entry too long: {len(ENTRY)} chars"
    path = None
    for target in ("/output", "output"):
        try:
            os.makedirs(target, exist_ok=True)
            path = os.path.join(target, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            break
        except OSError:
            continue
    if path is None:
        raise RuntimeError("no writable output directory")
    print(ENTRY)
    print(f"\n[{len(ENTRY)} chars, {len(ENTRY.split())} words -> {path}]")


if __name__ == "__main__":
    main()
