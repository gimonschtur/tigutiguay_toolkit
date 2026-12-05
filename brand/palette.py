"""Reads brand/palette.json. Shared by the MkDocs hook and the image scripts."""
import json
from pathlib import Path

PALETTE_FILE = Path(__file__).with_name("palette.json")


def load():
    """Returns {role: '#RRGGBB'} for every colour in palette.json."""
    data = json.loads(PALETTE_FILE.read_text(encoding="utf-8"))
    return {role: entry["hex"].upper() for role, entry in data.items() if not role.startswith("_")}


def shade(hex_color, amount):
    """Mixes a colour with black (amount < 0) or white (amount > 0), from -1 to 1."""
    r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
    target = 255 if amount > 0 else 0
    mix = lambda c: round(c + (target - c) * abs(amount))
    return "#{:02X}{:02X}{:02X}".format(mix(r), mix(g), mix(b))
