#!/usr/bin/env python3
"""Zero-dependency strict SVG validator for Spot Ink Illustrations (v1.0.0)."""
import sys, pathlib, xml.etree.ElementTree as ET

ALLOWED_LIGHT = {"#0A0A0A", "#FFFFFF", "#00C853", "#D4FF2A", "NONE", "TRANSPARENT"}
ALLOWED_DARK = ALLOWED_LIGHT | {"#2B302D", "#383E3A", "#222724"}
FORBIDDEN_TAGS = {"filter", "image", "script", "foreignObject"}

def local_name(tag: str) -> str:
    return tag.split("}", 1)[-1]

def audit_dir(root_dir: pathlib.Path, mode: str = "light") -> int:
    allowed = ALLOWED_DARK if mode == "dark" else ALLOWED_LIGHT
    svgs = sorted(root_dir.glob("*.svg"))
    if not svgs:
        print(f"[ERROR] No SVG files found in {root_dir}")
        return 1
    seen_ids = set()
    errors = 0
    for path in svgs:
        raw = path.read_text(encoding="utf-8")
        if "data:image" in raw:
            print(f"[ERROR] {path.name}: embedded raster data detected")
            errors += 1
        root = ET.fromstring(raw)
        if root.attrib.get("viewBox") != "0 0 240 240":
            print(f"[ERROR] {path.name}: viewBox must be 0 0 240 240")
            errors += 1
        for el in root.iter():
            tag = local_name(el.tag)
            if tag in FORBIDDEN_TAGS:
                print(f"[ERROR] {path.name}: forbidden element <{tag}>")
                errors += 1
            el_id = el.attrib.get("id")
            if el_id:
                if el_id in seen_ids:
                    print(f"[ERROR] {path.name}: duplicate ID {el_id}")
                    errors += 1
                seen_ids.add(el_id)
            for attr in ("fill", "stroke"):
                val = el.attrib.get(attr)
                if val:
                    norm = val.strip().upper()
                    if norm not in allowed and not norm.startswith("URL(#"):
                        print(f"[ERROR] {path.name}: disallowed {attr}={val}")
                        errors += 1
    print(f"[PASS] Audited {len(svgs)} SVGs ({mode}) -> {errors} errors" if errors == 0 else f"[FAIL] {errors} errors")
    return 0 if errors == 0 else 1

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 illustration_audit.py <svg-dir> [--dark]")
        sys.exit(2)
    mode = "dark" if "--dark" in sys.argv else "light"
    sys.exit(audit_dir(pathlib.Path(sys.argv[1]), mode))