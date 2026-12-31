#!/usr/bin/env python3
"""Checks one HTML page and the files it uses. No network, no packages.

Usage: check_page.py page.html [--root site-folder]
Exit code: 0 when there are no errors, 1 when there are, 2 when the page can't be read.
"""
import argparse
import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
PLACEHOLDER = re.compile(r"\{\{.*?\}\}|(?i:lorem ipsum|your app name)|\bTODO\b|\bTKTK\b", re.S)


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []          # (name, attributes, line)
        self.ids = set()
        self.text = []          # text a reader can see
        self.names = []         # buttons and links: [tag, attributes, line, text]
        self.heads = []         # headings: [level, line, text]
        self.titles = []
        self.summaries = []
        self.data = []          # JSON-LD blocks
        self.styles = []
        self.inline_scripts = 0
        self.stack = []

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        line = self.getpos()[0]
        self.tags.append((tag, a, line))
        if a.get("id"):
            self.ids.add(a["id"])
        if tag in ("button", "a"):
            self.names.append([tag, a, line, ""])
        if re.fullmatch(r"h[1-6]", tag):
            self.heads.append([int(tag[1]), line, ""])
        if tag == "summary":
            self.summaries.append("")
        if tag == "title" and "svg" not in self.stack:
            self.titles.append("")
        if tag == "img" and a.get("alt"):
            self._name(a["alt"])
        if tag == "script" and "src" not in a:
            if a.get("type") == "application/ld+json":
                self.data.append("")
            elif a.get("type") in (None, "", "module", "text/javascript"):
                self.inline_scripts += 1
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.stack:
            while self.stack.pop() != tag:
                pass

    def _name(self, s):
        for t in ("button", "a"):
            if t in self.stack:
                for n in reversed(self.names):
                    if n[0] == t:
                        n[3] += s
                        break

    def handle_data(self, s):
        top = self.stack[-1] if self.stack else ""
        if top == "script":
            if self.data and self.tags[-1][1].get("type") == "application/ld+json":
                self.data[-1] += s
            return
        if top == "style":
            self.styles.append(s)
            return
        if top == "title":
            if "svg" in self.stack:
                self._name(s)
            elif self.titles:
                self.titles[-1] += s
            return
        self.text.append(s)
        self._name(s)
        if "summary" in self.stack and self.summaries:
            self.summaries[-1] += s
        if self.heads and any(re.fullmatch(r"h[1-6]", t) for t in self.stack):
            self.heads[-1][2] += s


def squash(s):
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def walk(node):
    if isinstance(node, dict):
        yield node
        for v in node.values():
            yield from walk(v)
    elif isinstance(node, list):
        for v in node:
            yield from walk(v)


def check(path, root):
    errors, looks = [], []
    err = lambda s, line=None: errors.append((line, s))
    look = lambda s, line=None: looks.append((line, s))
    source = path.read_text(encoding="utf-8")
    p = Page()
    p.feed(source)
    p.close()
    seen = squash(" ".join(p.text))

    def attrs(tag):
        return [(a, n) for t, a, n in p.tags if t == tag]

    def meta(key):
        for a, _ in attrs("meta"):
            if key in (a.get("name"), a.get("property")):
                return a.get("content", "").strip()
        return ""

    # head
    if not next((a.get("lang") for a, _ in attrs("html")), ""):
        err('<html> has no lang, for example lang="en"')
    if "width=device-width" not in meta("viewport"):
        err("No viewport tag, so phones show the desktop page")
    if re.search(r"user-scalable\s*=\s*no|maximum-scale\s*=\s*1(\.0)?\b", meta("viewport")):
        err("The viewport tag stops people from zooming in")
    title = squash(p.titles[0]) if p.titles else ""
    if not title:
        err("No <title>")
    elif len(title) > 65:
        look(f"Title is {len(title)} characters; search results cut it at about 60")
    d = meta("description")
    if not d:
        err("No description tag")
    elif not 50 <= len(d) <= 165:
        look(f"Description is {len(d)} characters; 70 to 160 works best")
    if not any(a.get("rel") == "canonical" for a, _ in attrs("link")):
        look("No canonical link")
    if not any("icon" in a.get("rel", "").split() for a, _ in attrs("link")):
        look("No icon for the browser tab")
    for k in ("og:title", "og:description", "og:image", "og:url"):
        if not meta(k):
            err(f"No {k} tag, so shared links look bare")
    if meta("og:image") and not re.match(r"https?://", meta("og:image")):
        err("og:image must be a full https address")
    if not meta("twitter:card"):
        look("No twitter:card tag")

    # content
    h1 = [h for h in p.heads if h[0] == 1]
    if len(h1) != 1:
        err(f"{len(h1)} <h1> headings; a page needs exactly one")
    for a, b in zip(p.heads, p.heads[1:]):
        if b[0] > a[0] + 1:
            look(f"Heading jumps from h{a[0]} to h{b[0]}: “{squash(b[2])[:50]}”", b[1])
    for m in PLACEHOLDER.finditer(source):
        err(f"Leftover placeholder: {squash(m[0])[:60]}", source.count("\n", 0, m.start()) + 1)
    for a, n in attrs("img"):
        if "alt" not in a:
            err(f'Image without alt: {a.get("src", "")[:60]} (use alt="" if it is only decoration)', n)
        if not (a.get("width") and a.get("height")):
            look(f'Image without width and height, so the page may jump: {a.get("src", "")[:60]}', n)
    for tag, a, n, text in p.names:
        if tag == "a" and "href" not in a:
            continue
        if not (squash(text) or a.get("aria-label") or a.get("aria-labelledby") or a.get("title")):
            err(f"<{tag}> without a name for screen readers", n)
        if tag == "button" and "type" not in a:
            look(f'<button> without type="button": {squash(text)[:40]}', n)
    if p.inline_scripts:
        look(f"{p.inline_scripts} inline script(s); a strict content security policy blocks these")

    # links and files
    def local(url, base):
        u = urlsplit(url)
        if u.scheme or url.startswith("//") or not u.path:
            return None
        rel = unquote(u.path)
        return root / rel.lstrip("/") if rel.startswith("/") else base / rel

    def exists(f):
        return f.is_file() or (f.is_dir() and (f / "index.html").is_file()) or f.with_name(f.name + ".html").is_file()

    sheets = []
    for tag, a, n in p.tags:
        for key in ("href", "src", "poster"):
            url = a.get(key, "").strip()
            if not url or "{{" in url or (tag == "link" and a.get("rel") in ("canonical", "preconnect", "dns-prefetch")):
                continue
            if tag == "a" and url == "#":
                look("Link that goes nowhere (#)", n)
            elif url.startswith("#"):
                if len(url) > 1 and unquote(url[1:]) not in p.ids and url != "#top":
                    err(f"Link to a part that isn't on the page: {url}", n)
            else:
                f = local(url, path.parent)
                if f and not exists(f):
                    err(f"File not found: {url}", n)
                elif f and tag == "link" and "stylesheet" in a.get("rel", "") and f.is_file():
                    sheets.append(f)

    # css
    css = list(p.styles)
    for f in sheets:
        body = f.read_text(encoding="utf-8")
        css.append(body)
        for url in re.findall(r"url\(\s*['\"]?([^'\")]+)", re.sub(r"/\*.*?\*/", "", body, flags=re.S)):
            if not url.startswith(("data:", "#", "%23")):
                g = local(url, f.parent)
                if g and not g.exists():
                    err(f"{f.name}: file not found: {url}")
    css = re.sub(r"/\*.*?\*/", "", "\n".join(css), flags=re.S)
    if css.strip():
        if re.search(r"\b(animation|transition)\s*:", css) and "prefers-reduced-motion" not in css:
            err("The page moves, but has no prefers-reduced-motion rule")
        if re.search(r"outline\s*:\s*(none|0)\b", css) and ":focus-visible" not in css:
            err("Focus outline is removed and nothing replaces it")
        if not re.search(r"@media[^{]*(max-width|min-width|width\s*[<>])|@container", css):
            look("No rules for small screens")
        small = {float(x) for x in re.findall(r"font(?:-size)?\s*:[^;{}]*?\b(\d+(?:\.\d+)?)px", css)}
        small = sorted(x for x in small if 0 < x < 14)
        if small:
            look("Text under 14px: " + ", ".join(f"{x:g}px" for x in small))

    # structured data
    for block in p.data:
        if "{{" in block:
            continue
        try:
            data = json.loads(block)
        except ValueError as e:
            err(f"JSON-LD isn't valid JSON: {e}")
            continue
        for node in walk(data):
            kind = node.get("@type")
            if kind == "Question":
                q = squash(str(node.get("name", "")))
                a = node.get("acceptedAnswer")
                a = squash(re.sub(r"<[^>]+>", "", str(a.get("text", "")))) if isinstance(a, dict) else ""
                if q not in [squash(s) for s in p.summaries] and q not in seen:
                    err(f"Question in the page data isn't on the page: “{q[:60]}”")
                elif a and a not in seen:
                    look(f"Answer in the page data differs from the page: “{q[:60]}”")
            if kind == "Offer" and node.get("price") not in (None, "", 0, "0", "0.00"):
                price = str(node["price"])
                if price not in seen and price.removesuffix(".00") not in seen:
                    err(f"Price in the page data isn't on the page: {price}")
            if kind in ("AggregateRating", "Review"):
                look("Rating or review in the page data: make sure it's real and shown on the page")
    return errors, looks


def main():
    ap = argparse.ArgumentParser(description="Check a landing page before it ships.")
    ap.add_argument("page", type=Path)
    ap.add_argument("--root", type=Path, help="folder that / links point to (default: the page's folder)")
    o = ap.parse_args()
    if not o.page.is_file():
        print(f"Can't read {o.page}", file=sys.stderr)
        return 2
    errors, looks = check(o.page.resolve(), (o.root or o.page.parent).resolve())
    for name, found in (("Error", errors), ("Look", looks)):
        for line, text in found:
            print(f"{name:5}  {f'line {line}: ' if line else ''}{text}")
    print(f"{len(errors)} errors, {len(looks)} to look at")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
