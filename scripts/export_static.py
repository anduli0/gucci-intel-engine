#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Export a static snapshot of the Gucci Intelligence viewer.

Pulls every read API from the running local server (port 8790) and writes a
fully static site into C:\\Users\\andul\\gucci-intel-site — deployable to any
static host (GitHub Pages). The UI's relative fetches and client-side language
split make the same index.html work unchanged.
"""
import html
import json
import re
import shutil
import sys
import urllib.parse
import urllib.request
from pathlib import Path

import os

BASE = os.environ.get("EXPORT_BASE", "http://127.0.0.1:8790")
ROOT = Path(__file__).resolve().parent.parent
OUT = Path(os.environ.get("EXPORT_OUT", r"C:\Users\andul\gucci-intel-site"))

ENDPOINTS = ["summary", "timeseries", "reports", "sov", "luxury", "events",
             "pool", "news", "calendar", "ambassadors", "products"]



def _trim_white(im):
    """Crop plain white/near-white margins so the product sits centred in its
    tile (e.g. a sneaker shot in the bottom half of a tall white canvas was
    cropped out entirely on mobile). Photos without a white background are
    returned unchanged."""
    try:
        from PIL import ImageChops, Image as _I
        rgb = im.convert("RGB")
        w, h = rgb.size
        corners = [rgb.getpixel(xy) for xy in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1))]
        if not all(min(c) >= 235 for c in corners):
            return im
        diff = ImageChops.difference(rgb, _I.new("RGB", rgb.size, (255, 255, 255))).convert("L")
        box = diff.point(lambda v: 255 if v > 18 else 0).getbbox()
        if not box:
            return im
        bw, bh = box[2] - box[0], box[3] - box[1]
        if bw * bh > 0.85 * w * h:
            return im
        pad = int(max(bw, bh) * 0.06)
        side = max(bw, bh) + 2 * pad          # square canvas, product centred
        out = _I.new("RGB", (side, side), (255, 255, 255))
        crop = rgb.crop(box)
        out.paste(crop, (side // 2 - bw // 2, side // 2 - bh // 2))
        return out
    except Exception:
        return im

SITE = "https://anduli0.github.io/gucci-intel-site/"
EN_MARK = "<!-- ===== ENGLISH EDITION ===== -->"


def share_page(rel, text, lang):
    """A tiny page per report: chat apps read its card (GG image, title, first line), people land on the report."""
    plain = lambda s: re.sub(r"\s*\[\d+\]", "", s).strip()
    title = re.search(r"^# (.+)$", text, re.M)
    lead = re.search(r"^## (?:핵심 요약|Key [Ss]ummary)[^\n]*\n+([^#!\n].*)$", text, re.M)
    title = html.escape(plain(title.group(1)) if title else "Gucci Intelligence")
    desc = html.escape(plain(lead.group(1))[:120] if lead else "Gucci Intelligence")
    target = "../../?r=" + urllib.parse.quote(rel, safe="/") + ("&lang=en" if lang == "en" else "")
    return f"""<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>{title}</title>
<meta property="og:type" content="article"><meta property="og:site_name" content="Gucci Intelligence">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}share-card.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="600">
<meta name="twitter:card" content="summary_large_image">
<script>location.replace({json.dumps(target)})</script></head>
<body style="background:#0f0e0c"><a style="color:#c9a24b" href="{html.escape(target)}">{title}</a></body></html>
"""


def get(path):
    with urllib.request.urlopen(BASE + path, timeout=30) as r:
        return r.read()


def main():
    (OUT / "api" / "report").mkdir(parents=True, exist_ok=True)
    (OUT / "product-images").mkdir(parents=True, exist_ok=True)

    # 1. JSON APIs (extensionless files; fetch().json() ignores content-type)
    for ep in ENDPOINTS:
        (OUT / "api" / ep).write_bytes(get(f"/api/{ep}"))

    # 2. Static stubs: viewer mode, no runner
    # "static": true tells the UI to switch run control to the remote engine.
    # ui_mtime = index.html mtime: open pages poll this and self-reload when a
    # newer UI ships, so stale phone tabs heal without a manual hard refresh.
    ui_stamp = int((ROOT / "app" / "ui" / "index.html").stat().st_mtime)
    (OUT / "api" / "status").write_text(json.dumps({
        "static": True, "readonly": True, "running": False, "cmd": None, "arg": "",
        "started": None, "exit": None, "log": None, "auth_error": False,
        "claude_available": False, "ui_mtime": ui_stamp, "root": ""}), encoding="utf-8")
    (OUT / "api" / "runlog").write_text('{"lines": []}', encoding="utf-8")

    # 3. Full report files (client splits KO/EN)
    reports = json.loads(get("/api/reports"))["reports"]
    for r in reports:
        rel = r["path"]
        dest = OUT / "api" / "report" / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        data = get("/api/report/" + urllib.parse.quote(rel, safe="/"))
        dest.write_bytes(data)
        halves = json.loads(data).get("content", "").split(EN_MARK)
        for lang, suffix, text in zip(("ko", "en"), ("", "-en"), halves):
            page = OUT / "s" / (rel.removesuffix(".md") + suffix + ".html")
            page.parent.mkdir(parents=True, exist_ok=True)
            page.write_text(share_page(rel, text, lang), encoding="utf-8")

    # 4. UI shell + icons + manifest
    ui = ROOT / "app" / "ui"
    shutil.copy2(ui / "index.html", OUT / "index.html")
    for name in ("icon-180.png", "icon-192.png", "icon-512.png", "share-card.jpg", "bgm.mp3", "manifest.webmanifest"):
        shutil.copy2(ui / name, OUT / name)
    # Christmas edition bundle (inert when the switch in index.html is off)
    if (ui / "xmas").exists():
        shutil.copytree(ui / "xmas", OUT / "xmas", dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("README.md", "icons"))

    # 5. Product images — shrink at export time (UI renders them at ~118-480px;
    # originals stay untouched in data/products/images). Falls back to a plain
    # copy if Pillow is unavailable or a file can't be decoded.
    img_src = ROOT / "data" / "products" / "images"
    if img_src.exists():
        try:
            from PIL import Image
        except ImportError:
            Image = None
        for p in img_src.iterdir():
            if not p.is_file():
                continue
            dest = OUT / "product-images" / p.name
            if Image is None:
                shutil.copy2(p, dest)
                continue
            try:
                im = Image.open(p)
                im = _trim_white(im)
                im.thumbnail((640, 640))
                if p.suffix.lower() == ".webp":
                    im.save(dest, "WEBP", quality=80, method=6)
                else:
                    if im.mode not in ("RGB", "L"):
                        im = im.convert("RGB")
                    im.save(dest, "JPEG", quality=80, optimize=True, progressive=True)
            except Exception:
                shutil.copy2(p, dest)

    # 6. Hosting hygiene: no search indexing, no jekyll processing
    (OUT / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")

    n_imgs = len(list((OUT / "product-images").iterdir()))
    print(f"static export OK: {OUT} | api {len(ENDPOINTS)+2}, reports {len(reports)}, images {n_imgs}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
