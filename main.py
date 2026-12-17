import os
from pathlib import Path

TEXT = (
    "Sift 5g ceremonial matcha into a bowl. Add 15g warm water and stir to a smooth paste, "
    "then add 35g more and whisk in a fast M shape for 20 seconds until frothy. "
    "Fill a 400ml glass with 120g ice, 180g cold milk and 10g simple syrup. "
    "Pour the matcha slowly over the milk for clean green-and-white layers. "
    "Tip: whisk with 75°C water to keep it bright—hotter turns matcha bitter."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
