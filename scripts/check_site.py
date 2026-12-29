from html.parser import HTMLParser
from pathlib import Path
import sys

REQUIRED_IDS = [
    "home", "domains", "lab", "calculators", "automation",
    "knowledge", "workspace", "about", "sources"
]

class SiteCheck(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.title_seen = False
        self.html_lang_fa = False
        self.external_links = 0
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "html" and attrs.get("lang") == "fa" and attrs.get("dir") == "rtl":
            self.html_lang_fa = True
        if tag == "a" and attrs.get("href", "").startswith("https://"):
            self.external_links += 1
    def handle_data(self, data):
        if data.strip() and self.get_starttag_text() and "<title" in self.get_starttag_text():
            self.title_seen = True

def main():
    path = Path("index.html")
    if not path.exists():
        print("FAIL: index.html missing")
        return 1
    parser = SiteCheck()
    parser.feed(path.read_text(encoding="utf-8"))
    missing = sorted(set(REQUIRED_IDS) - parser.ids)
    if missing:
        print("FAIL: required sections missing:", ", ".join(missing))
        return 1
    text = path.read_text(encoding="utf-8")
    if "<title>" not in text or "آگری‌نکسا" not in text:
        print("FAIL: title/brand missing")
        return 1
    if not parser.html_lang_fa:
        print("FAIL: Persian RTL document metadata missing")
        return 1
    if parser.external_links < 5:
        print("FAIL: too few reference links")
        return 1
    if "localStorage" not in text:
        print("FAIL: expected local workspace persistence not found")
        return 1
    print("PASS: sections, brand, Persian RTL, references and local workspace found.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
