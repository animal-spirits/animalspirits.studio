"""Fail if an HTML file does not parse or links a local file that does not exist."""
import sys
from html.parser import HTMLParser
from pathlib import Path


class Links(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.local: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for k, v in attrs:
            if k in ("href", "src") and v and not v.startswith(("http:", "https:", "#", "mailto:", "data:")):
                self.local.append(v.split("#")[0].split("?")[0])


for name in sys.argv[1:]:
    p = Links()
    p.feed(Path(name).read_text(encoding="utf-8"))
    p.close()
    missing = [f for f in p.local if not (Path(name).parent / f.lstrip("/")).is_file()]
    if missing:
        sys.exit(f"{name}: missing {missing}")
    print(f"{name}: ok, {len(p.local)} local links")
