"""Check the Quarto source and optionally the generated website's local links."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote
import argparse
import re
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
FOLDERS = ("projects", "publications", "notes")
errors = []

def check(condition, message):
    if not condition:
        errors.append(message)

def meta(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not match:
        errors.append(f"{path.relative_to(ROOT)}: missing YAML front matter")
        return {}, text
    data = yaml.safe_load(match.group(1))
    return data or {}, text[match.end():]

def source_check():
    config = yaml.safe_load((ROOT / "_quarto.yml").read_text())
    check(config["project"]["type"] == "website", "Quarto project must be a website")
    for item in config["website"]["navbar"]["left"]:
        check((ROOT / item["href"]).is_file(), f"Missing navbar target: {item['href']}")
    documents = sorted(ROOT.glob("*.qmd"))
    for folder in FOLDERS:
        documents += sorted((ROOT / folder).glob("*.qmd"))
    seen = set()
    for path in documents:
        data, body = meta(path)
        location = path.relative_to(ROOT)
        check(bool(data.get("title") or data.get("pagetitle")), f"{location}: needs a title")
        if path.parent.name in FOLDERS:
            title = data.get("title")
            check(title not in seen, f"Duplicate entry title: {title}")
            seen.add(title)
            check(bool(data.get("description")), f"{location}: missing description")
            if path.parent.name == "publications":
                check(bool(data.get("date")), f"{location}: missing publication date")
            if path.parent.name == "projects":
                check(isinstance(data.get("priority"), (int, float)), f"{location}: missing numeric priority")
        if data.get("image"):
            check((path.parent / data["image"]).is_file(), f"{location}: missing image {data['image']}")
        for linked in re.findall(r"\]\(([^\s)]+)\)", body):
            u = urlparse(linked)
            if not u.scheme and not linked.startswith("#"):
                check((path.parent / unquote(u.path)).exists(), f"{location}: broken source link {linked}")
        check(not re.search(r"<\/?(?:html|div|script|iframe|body)\b", body, re.I),
              f"{location}: handwritten HTML found")
    print(f"Checked {len(documents)} Quarto documents and navigation.")

class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
    def handle_starttag(self, tag, attrs):
        self.refs.extend(v for k, v in attrs if k in {"href", "src"} and v)

def rendered_check():
    output = ROOT / "_site"
    check((output / "index.html").is_file(), "Missing rendered index.html")
    for folder in FOLDERS:
        for path in (ROOT / folder).glob("*.qmd"):
            check((output / folder / f"{path.stem}.html").exists(),
                  f"Missing rendered entry: {folder}/{path.stem}.html")
    html_files = sorted(output.rglob("*.html"))
    for page in html_files:
        parser = LinkParser()
        parser.feed(page.read_text(encoding="utf-8"))
        for ref in parser.refs:
            u = urlparse(ref)
            if u.scheme or u.netloc or not u.path:
                continue
            path = unquote(u.path)
            dest = output / path.lstrip("/") if path.startswith("/") else page.parent / path
            check(dest.exists(), f"{page.relative_to(output)}: broken local link {ref}")
    print(f"Checked links in {len(html_files)} rendered HTML pages.")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rendered", action="store_true")
    args = parser.parse_args()
    source_check()
    if args.rendered:
        rendered_check()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        raise SystemExit(1)
    print("All checks passed.")

if __name__ == "__main__":
    main()
