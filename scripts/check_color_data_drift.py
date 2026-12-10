"""CI drift check: data/color-names.json must match the TS table and the
generated Python table. Exits non-zero on any mismatch.

Run from the repo root:  python3 scripts/check_color_data_drift.py
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def from_json() -> dict[str, str]:
    return json.loads((ROOT / "data/color-names.json").read_text())


def from_typescript() -> dict[str, str]:
    text = (ROOT / "src/internal/color-names.ts").read_text()
    # Names with apostrophes are double-quoted in the TS table; match both.
    pairs = re.findall(
        r"\['([0-9A-F]{6})',\s*(?:'((?:[^'\\]|\\.)*)'|\"([^\"]*)\")\]", text
    )
    return {hex_code: single or double for hex_code, single, double in pairs}


def from_python() -> dict[str, str]:
    sys.path.insert(0, str(ROOT / "python/src"))
    from hex_color_to_color_name._color_names import COLOR_NAMES

    return COLOR_NAMES


def main() -> int:
    tables = {
        "json": from_json(),
        "typescript": from_typescript(),
        "python": from_python(),
    }
    sizes = {name: len(table) for name, table in tables.items()}
    if (
        len(set(sizes.values())) != 1
        or tables["json"] != tables["typescript"]
        or tables["json"] != tables["python"]
    ):
        print(f"Color data drift detected: sizes={sizes}", file=sys.stderr)
        return 1
    print(f"Color data in sync: {sizes['json']} entries in json/typescript/python")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
