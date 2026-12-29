from html.parser import HTMLParser
from pathlib import Path
import re
import sys

REQUIRED_IDS = {
    "home", "domains", "lab", "calculators", "automation",
    "knowledge", "workspace", "about", "landscape", "sources"
}

class SiteCheck(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.fragments = []
        self.external_links = 0
        self.unsafe_blank_links = []
        self.html_lang_fa = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        if tag == "html" and attrs.get("lang") == "fa" and attrs.get("dir") == "rtl":
            self.html_lang_fa = True
        if tag == "a":
            href = attrs.get("href", "")
            if href.startswith("#"):
                self.fragments.append(href[1:])
            if href.startswith("https://"):
                self.external_links += 1
            if attrs.get("target") == "_blank":
                rel = set(attrs.get("rel", "").lower().split())
                if not {"noopener", "noreferrer"}.issubset(rel):
                    self.unsafe_blank_links.append(href)

def main():
    path = Path("index.html")
    if not path.exists():
        print("FAIL: index.html missing")
        return 1

    html = path.read_text(encoding="utf-8")
    parser = SiteCheck()
    parser.feed(html)

    ids = set(parser.ids)
    missing = sorted(REQUIRED_IDS - ids)
    duplicates = sorted({x for x in parser.ids if parser.ids.count(x) > 1})
    broken = sorted(set(parser.fragments) - ids)

    errors = []
    if missing:
        errors.append("required sections missing: " + ", ".join(missing))
    if duplicates:
        errors.append("duplicate ids: " + ", ".join(duplicates))
    if broken:
        errors.append("broken internal links: " + ", ".join("#" + x for x in broken))
    if parser.unsafe_blank_links:
        errors.append("target=_blank links missing noopener+noreferrer: " + ", ".join(parser.unsafe_blank_links[:5]))
    if "<title>" not in html or "آگری‌نکسا" not in html:
        errors.append("title/brand missing")
    if not parser.html_lang_fa:
        errors.append("Persian RTL document metadata missing")
    if parser.external_links < 10:
        errors.append("too few external reference links")
    if "localStorage" not in html:
        errors.append("expected local workspace persistence not found")
    if re.search(r"(?:sk|ghp|github_pat)_[A-Za-z0-9]{20,}", html):
        errors.append("possible hard-coded GitHub credential detected")

    if errors:
        for error in errors:
            print("FAIL:", error)
        return 1

    print("PASS: required sections, unique IDs, internal links, safe external targets, Persian RTL, references and local workspace.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
