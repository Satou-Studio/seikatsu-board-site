#!/usr/bin/env python3
"""Check the buildless site's links, anchors and unmodified PNG dimensions."""

import hashlib
import json
import struct
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.ids = set()
        self.links = []
        self.images = []
        self.h1_count = 0
        self.lang = None

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if "id" in attrs:
            assert attrs["id"] not in self.ids, f"{self.path.name}: duplicate ID"
            self.ids.add(attrs["id"])
        if tag == "html":
            self.lang = attrs.get("lang")
        if tag == "h1":
            self.h1_count += 1
        if tag in {"a", "link"} and "href" in attrs:
            self.links.append(attrs["href"])
        if tag == "img":
            self.images.append(attrs)


def main():
    pages = {}
    for path in sorted(ROOT.glob("*.html")):
        page = Page(path)
        page.feed(path.read_text(encoding="utf-8"))
        assert page.lang == "ja", f"{path.name}: missing Japanese language"
        assert page.h1_count == 1, f"{path.name}: expected one main heading"
        pages[path] = page

    link_count = image_count = 0
    image_files = set()
    for path, page in pages.items():
        for href in page.links:
            parsed = urlsplit(href)
            if parsed.scheme or parsed.netloc:
                assert parsed.scheme in {"https", "mailto"}, f"Unsafe URL: {href}"
                if parsed.scheme == "mailto":
                    assert parsed.path == "satoustudio.apps@gmail.com", "Unexpected mailbox"
                continue
            target = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
            assert target.is_relative_to(ROOT), f"Escaping site root: {href}"
            assert target.is_file(), f"{path.name}: missing {href}"
            if parsed.fragment and target in pages:
                assert unquote(parsed.fragment) in pages[target].ids, f"Missing anchor: {href}"
            link_count += 1

        for attrs in page.images:
            assert attrs.get("alt", "").strip(), f"{path.name}: missing image description"
            target = (path.parent / attrs["src"]).resolve()
            assert target.is_relative_to(ROOT), "Image escapes site root"
            data = target.read_bytes()
            assert data[:8] == b"\x89PNG\r\n\x1a\n", f"Not a PNG: {target.name}"
            width, height = struct.unpack(">II", data[16:24])
            assert (int(attrs["width"]), int(attrs["height"])) == (width, height), (
                f"{path.name}: incorrect dimensions for {target.name}: {width}x{height}"
            )
            image_files.add(str(target.relative_to(ROOT)))
            image_count += 1

    manifest = json.loads((ROOT / "assets/captures-2026-11-03.json").read_text(encoding="utf-8"))
    for record in manifest["images"]:
        asset = ROOT / "assets" / record["file"]
        assert hashlib.sha256(asset.read_bytes()).hexdigest() == record["sha256"], (
            f"Unmatched source hash: {record['file']}"
        )

    print(json.dumps({
        "result": "passed",
        "pages": len(pages),
        "internal_links": link_count,
        "image_elements": image_count,
        "image_files": sorted(image_files),
        "checks": ["Japanese language", "main headings", "unique IDs", "local files",
                   "fragment targets", "HTTPS or dedicated email", "image alt text",
                   "actual PNG dimensions", "five unmodified capture hashes"],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
