#!/usr/bin/env python3
"""Check the profile README, optionally verifying the public R2 objects."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

CDN = "https://cdn.belaleeai.com/github-profile/"
MIME = {"png": "image/png", "webp": "image/webp", "svg": "image/svg+xml"}
KEY = re.compile(r"[a-z0-9-]+-([0-9a-f]{10})\.(png|webp|svg)")
ROOT = Path(__file__).resolve().parents[1]


class Artwork(HTMLParser):
    """Banner and contact images are HTML. Shields badges use Markdown."""

    def __init__(self):
        super().__init__()
        self.links = []
        self.images = []
        self.sources = []
        self.destinations = []
        self.errors = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "a":
            self.current = data.get("href") or ""
            self.links.append(self.current)
        if tag == "source":
            src = data.get("srcset") or ""
            if not src.startswith(CDN):
                self.errors.append(f"Check compact image at line {self.getpos()[0]}")
            self.sources.append(src)
        if tag == "img":
            src = data.get("src") or ""
            if not (data.get("alt") or "").strip():
                self.errors.append(f"Missing alt at line {self.getpos()[0]}")
            if not src.startswith(CDN):
                self.errors.append(f"Check image location at line {self.getpos()[0]}")
            if self.images:  # The personal site cover is a preview until launch.
                self.destinations.append((self.current, self.getpos()[0]))
            self.images.append(src)

    def handle_endtag(self, tag):
        if tag == "a":
            self.current = None


def inspect_readme(text):
    page = Artwork()
    page.feed(text)
    page.close()
    errors = list(page.errors)
    if not page.images:
        errors.append("Expected a profile cover")
    for section in ("ACCOUNTS", "WORKS", "STATS"):
        start, end = (f"<!-- {section}-{s} -->" for s in ("START", "END"))
        if text.count(start) != 1 or text.count(end) != 1 or text.find(start) >= text.find(end):
            errors.append(f"Check the {section} markers")
    text_links = re.findall(r"\]\(([^)\s]+)\)", text)
    # HTML cards and Markdown text links must stay in sync when a project moves.
    for href, line in page.destinations:
        if not href:
            errors.append(f"Unlinked artwork at line {line}")
        elif href not in text_links:
            errors.append(f"Missing matching text link for artwork at line {line}")
    links = page.links + text_links
    headings = set(re.findall(r"^## (.+)$", text, re.M))
    for url in links:
        if url.startswith("#"):
            if url[1:] not in headings:
                errors.append(f"Missing section {url}")
        elif not url.startswith(("https://", "mailto:")):
            errors.append(f"Check destination {url!r}")
    objects = {url[len(CDN):] for url in links + page.images + page.sources if url.startswith(CDN)}
    for key in sorted(objects):
        if not KEY.fullmatch(key):
            errors.append(f"Expected a versioned object name for {key}")
    return sorted(objects), errors


def check_object(key):
    digest, ext = KEY.fullmatch(key).groups()
    req = Request(CDN + key, headers={"User-Agent": "belalee-profile-check"})
    try:
        with urlopen(req, timeout=20) as res:
            if res.status != 200 or urlsplit(res.url).netloc != urlsplit(CDN).netloc:
                return f"{key} did not return a public image"
            if res.headers.get_content_type() != MIME[ext]:
                return f"{key} has an unexpected content type"
            content = sha256()
            for chunk in iter(lambda: res.read(65536), b""):
                content.update(chunk)
            if not content.hexdigest().startswith(digest):
                return f"{key} differs from the original artwork"
    except OSError as exc:
        return f"{key} could not be read ({exc})"
    return None


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--online", action="store_true", help="check CDN responses and SHA-256")
    args = cli.parse_args()
    objects, errors = inspect_readme((ROOT / "README.md").read_text(encoding="utf-8"))
    if args.online and not errors:
        with ThreadPoolExecutor(max_workers=5) as pool:
            errors.extend(msg for msg in pool.map(check_object, objects) if msg)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    action = "verified online" if args.online else "referenced"
    print(f"README OK. {len(objects)} versioned assets {action}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
