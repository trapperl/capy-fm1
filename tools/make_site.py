#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Put the web installer together: web/, the packages at the top of the repository and firmware.json, which tells the
page what each package is and its SHA-256. No toolchain is needed. .github/workflows/pages.yml publishes the result.

  python3 tools/make_site.py [OUT]      (default: build/site)
  python3 -m http.server -d build/site  then open http://localhost:8000 in Chrome or Edge
"""
import datetime
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import fm1_install  # noqa: E402
import fm1pkg_make  # noqa: E402

THEMES = [("capy", "Capy", "docs/screen-hello.png"), ("dino", "Dino", "docs/dino-hello.png"),
          ("robo", "Robo", "docs/robo-hello.png")]


def built(name):
    """the day the package was last committed (today, if it has changed since), or None (no git here)"""
    r = subprocess.run(["git", "status", "--porcelain", "--", name], cwd=ROOT, capture_output=True, text=True)
    if r.stdout.strip():
        return datetime.date.today().isoformat()
    r = subprocess.run(["git", "log", "-1", "--format=%cs", "--", name], cwd=ROOT, capture_output=True, text=True)
    return r.stdout.strip() or None


def version(image, name):
    """the version the FM-1 shows when it starts ("CAPY 0.4"), read from the firmware inside the package"""
    count = int.from_bytes(fm1_install._dec(image[:0x40])[8:10], "little")
    for i in range(count):
        e = fm1_install._dec(image[0x40 + i * 0x50:0x90 + i * 0x50])
        if int.from_bytes(e[0:2], "little") == 0:                   # flash.bin; its app area begins at 0x4000
            off, size = int.from_bytes(e[8:12], "little"), int.from_bytes(e[12:16], "little")
            app = bytearray(image[off + 0x4000:off + size])
            fm1pkg_make.sfc(app, 0, len(app), 0, fm1pkg_make.KEY)
            m = re.search(rb"%s (\d\.\d(?:\.\d)?)\0" % name.upper().encode(), app)
            if m:
                return m[1].decode()
    raise SystemExit(f"{name}: no version found in the package")


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "build/site"
    out.mkdir(parents=True, exist_ok=True)
    for name in ("index.html", "fm1ota.js", "fm1pkg.js"):
        shutil.copy(ROOT / "web" / name, out)
    shutil.copy(ROOT / "docs/controls.svg", out)
    entries = []
    for ident, name, picture in THEMES:
        path = ROOT / f"{ident}.fwsc"
        product, image = fm1_install.load_package(str(path), False)     # a damaged package stops the publishing here
        if not product.startswith("FM-1_"):
            raise SystemExit(f"{path.name}: made for {product}, not the FM-1")
        shutil.copy(path, out)
        shutil.copy(ROOT / picture, out / f"{ident}.png")
        entries.append({"id": ident, "name": name, "file": path.name, "product": product,
                        "version": version(image, name), "date": built(path.name),
                        "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        print(f"{path.name}: {entries[-1]['version']}, {product}")
    (out / "firmware.json").write_text(json.dumps(entries, indent=1) + "\n")
    print(f"site: {out}")


if __name__ == "__main__":
    main()
