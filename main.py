"""Write a router's excuse for refusing a smart fridge's demand for admin access."""

import os
from pathlib import Path


LINE = "I cut the Wi-Fi when your smart fridge requested admin access; I refuse to be micromanaged by a filing cabinet full of ham."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(LINE + "\n", encoding="utf-8")
    written_text = output_file.read_text(encoding="utf-8")
    assert written_text == LINE + "\n"
    assert 1 <= len(written_text.removesuffix("\n")) <= 200


if __name__ == "__main__":
    main()
