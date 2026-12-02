import json
import sys
from pathlib import Path

REQUIRED_KEYS = ("themeName", "formatVersion", "canvas", "barcode")


def validate_layout(path: Path) -> int:
    data = json.loads(path.read_text(encoding="utf-8"))
    missing = [k for k in REQUIRED_KEYS if k not in data]
    if missing:
        print(f"Missing keys: {', '.join(missing)}", file=sys.stderr)
        return 1
    w = int(data["canvas"].get("width", 0))
    h = int(data["canvas"].get("height", 0))
    if w < 320 or h < 200:
        print(f"Canvas too small for Wallet pass: {w}x{h}", file=sys.stderr)
        return 1
    print(f"OK theme='{data['themeName']}' canvas={w}x{h} barcode={data['barcode'].get('type')}")
    return 0


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("configs/pass_layout.json")
    raise SystemExit(validate_layout(target))
