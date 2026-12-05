"""MkDocs hook: builds the site colours from brand/palette.json and publishes the file.

The Apps Script reads the published copy at <site>/brand/palette.json.
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "brand"))
import palette  # noqa: E402


def on_pre_build(config):
    p = palette.load()
    css = [":root {"]
    css += [f"  --tt-{role}: {hex_color};" for role, hex_color in p.items()]
    css += [
        f"  --tt-dark-light: {palette.shade(p['dark'], 0.15)};",
        f"  --tt-dark-deep: {palette.shade(p['dark'], -0.25)};",
        "}",
    ]
    out = Path(config["docs_dir"]) / "stylesheets" / "palette.css"
    out.write_text("/* Generated from brand/palette.json. Do not edit. */\n" + "\n".join(css) + "\n", encoding="utf-8")


def on_post_build(config):
    target = Path(config["site_dir"]) / "brand"
    target.mkdir(parents=True, exist_ok=True)
    shutil.copy(palette.PALETTE_FILE, target / "palette.json")
