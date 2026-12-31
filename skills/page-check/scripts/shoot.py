#!/usr/bin/env python3
"""Takes desktop and phone pictures of a page with Chrome, without opening a window.

Usage: shoot.py page.html|https://… out-folder [--height 5000] [--wait 4000]
Writes desktop.png, desktop-long.png, phone.png and phone-long.png. The long ones are taken with reduced motion.
"""
import argparse
import html
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

NAMES = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "brave-browser", "chrome", "msedge"]
MAC = ["Google Chrome", "Chromium", "Microsoft Edge", "Brave Browser"]
WIN = [r"Google\Chrome\Application\chrome.exe", r"Microsoft\Edge\Application\msedge.exe"]


def browser():
    if os.environ.get("CHROME"):
        return os.environ["CHROME"]
    for n in NAMES:
        if shutil.which(n):
            return shutil.which(n)
    places = [Path(f"/Applications/{n}.app/Contents/MacOS/{n}") for n in MAC]
    places += [Path(os.environ[k]) / w for k in ("ProgramFiles", "ProgramFiles(x86)") if k in os.environ for w in WIN]
    return next((str(f) for f in places if f.is_file()), None)


def main():
    ap = argparse.ArgumentParser(description="Take pictures of a page.")
    ap.add_argument("page")
    ap.add_argument("out", type=Path)
    ap.add_argument("--height", type=int, default=5000, help="height of the long pictures")
    ap.add_argument("--wait", type=int, default=4000, help="page time to let pass first, in milliseconds")
    o = ap.parse_args()
    exe = browser()
    if not exe:
        sys.exit("No Chrome, Chromium, Edge or Brave found. Set CHROME to the program's path.")
    url = o.page
    if not url.startswith(("http://", "https://", "file://")):
        f = Path(o.page).resolve()
        if not f.is_file():
            sys.exit(f"Can't read {o.page}")
        url = f.as_uri()
    o.out.mkdir(parents=True, exist_ok=True)
    failed = False
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        for name, w, h in [("desktop", 1440, 900), ("desktop-long", 1440, o.height), ("phone", 390, 844), ("phone-long", 390, o.height)]:
            target = url
            if w < 500:
                # Chrome windows can't be this narrow, so the page goes in a frame of the right width
                frame = Path(tmp) / f"{name}.html"
                frame.write_text(f'<!doctype html><body style="margin:0"><iframe src="{html.escape(url)}" style="display:block;border:0;width:{w}px;height:{h}px"></iframe>', encoding="utf-8")
                target = frame.as_uri()
            png = (o.out / f"{name}.png").resolve()
            png.unlink(missing_ok=True)
            cmd = [exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", "--allow-file-access-from-files",
                   f"--user-data-dir={tmp}/profile", f"--window-size={max(w, 500)},{h}", f"--virtual-time-budget={o.wait}", f"--screenshot={png}", target]
            if name.endswith("-long"):
                cmd.insert(1, "--force-prefers-reduced-motion")  # so blocks that fade in on scroll are all there
            try:
                subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)
            except subprocess.TimeoutExpired:
                pass
            ok = png.is_file()
            failed |= not ok
            print(png if ok else f"Failed: {name}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
