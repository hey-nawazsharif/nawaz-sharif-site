#!/usr/bin/env python3
"""Quality gate for stateful AI agents & blackboard memory article with 4 original SVGs."""
from pathlib import Path
from html.parser import HTMLParser
from xml.etree import ElementTree as ET
import math
import json
import re

ROOT = Path(__file__).resolve().parents[1]
SLUG = "stateful-ai-agents-blackboard-memory-explained"
article = (ROOT / (SLUG + ".html")).read_text(encoding="utf8")
home = (ROOT / "index.html").read_text(encoding="utf8")
archive = (ROOT / "articles.html").read_text(encoding="utf8")
sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf8")
sql = (ROOT / "workers/migrations/0011_stateful_ai_blackboard_article.sql").read_text(encoding="utf8")


class ArticleParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.images = []
        self.figures = 0
        self.captions = 0
        self.in_schema = False
        self.ld = ""
        self.headings = []
        self.in_heading = False
        self.heading_text = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "img":
            self.images.append(a)
        if tag == "figure":
            self.figures += 1
        if tag == "figcaption":
            self.captions += 1
        if tag == "script" and a.get("type") == "application/ld+json":
            self.in_schema = True
        if tag == "h2":
            self.in_heading = True
            self.heading_text = []

    def handle_data(self, data):
        if self.in_schema:
            self.ld += data
        if self.in_heading:
            self.heading_text.append(data)

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_schema = False
        if tag == "h2" and self.in_heading:
            self.headings.append("".join(self.heading_text))
            self.in_heading = False


p = ArticleParser()
p.feed(article)

assets = {
    "assets/stateful-ai-stateless-vs-blackboard.svg",
    "assets/stateful-ai-swarm-coordination-loop.svg",
    "assets/stateful-ai-token-cost-math.svg",
    "assets/stateful-ai-reliability-audit-gaps.svg",
}
assert len(p.images) == len(assets) == p.figures == p.captions == 4, "4 original illustrations required"
assert {im["src"].lstrip("/") for im in p.images} == assets
for im in p.images:
    assert len(im.get("alt", "")) >= 70
    assert im.get("loading") == "lazy" and im.get("decoding") == "async"
    assert im.get("width") == "1200"
    assert int(im.get("height", 0)) >= 500
for path in assets:
    image = ROOT / path
    assert image.exists(), path
    doc = ET.parse(image).getroot()
    assert doc.tag == "{http://www.w3.org/2000/svg}svg"
    assert "viewBox" in doc.attrib
    ns = {"svg": "http://www.w3.org/2000/svg"}
    assert doc.find("svg:title", ns) is not None
    assert doc.find("svg:desc", ns) is not None
    assert len(image.read_text(encoding="utf8")) > 2000

data = json.loads(p.ld)
assert data["@type"] == "BlogPosting"
assert data["mainEntityOfPage"] == "https://nawazsharif.in/" + SLUG
assert data["datePublished"] == "2026-12-26"
assert f'<link rel="canonical" href="https://nawazsharif.in/{SLUG}">' in article
assert 'href="/style.css"' in article and 'src="/consent.js"' in article
assert len(p.headings) >= 14

for term in (
    "blackboard", "observation", "analysis", "calculation", "strategy", "gap",
    "Harvey LAB", "DELTA", "6,428", "1,478", "1,203", "97.0%",
    "JAFZA-2019-08771", "34-2187650", "Zenith Petrochemical", "Zenith Petrochem",
    "Zenith Petroleum", "Pinnacle Industrial Solutions", "Pinnacle Industrial Services",
    "blackboard.py", "@iqidis/blackboard-mcp", "195,000", "2,000,000", "10.3",
    "not a guaranteed apples-to-apples", "lower-bound arithmetic illustration",
):
    assert term.lower() in article.lower(), "Missing concept: " + term

for url in (
    "github.com/dl1683/irys-stateful-swarms",
    "www.irys.ai/research",
    "hack2skill.com/event/irys_hackathon",
    "arxiv.org/abs/2307.03172",
    "arxiv.org/abs/1706.03762",
):
    assert url in article, "Missing source: " + url

# Independent arithmetic checks matching the authored guide
assert 20 * 100_000 == 2_000_000
assert 100_000 + 19 * 5_000 == 195_000
assert math.isclose(2_000_000 / 195_000, 10.2564, rel_tol=1e-3)
assert math.isclose((100 / 4.64) * 0.325, 7.004, rel_tol=1e-2)
assert math.isclose((100 / 8.00) * 0.197, 2.4625, rel_tol=1e-2)
assert 1203 + 0 + 0 + 85 + 67 + 123 == 1478
assert 2400 + 582 + 1998 + 390 + 538 + 520 == 6428
assert 1197 + 582 + 1998 + 305 + 471 + 397 == 4950
assert math.isclose(6237 / 6428 * 100, 97.028, rel_tol=1e-2)

for content in (home, archive):
    assert re.search(
        r'<a\b[^>]*href="/' + SLUG + r'"[^>]*target="_blank"[^>]*rel="noopener noreferrer"',
        content,
    ), "Missing safe new-tab website link"
assert f"https://nawazsharif.in/{SLUG}</loc>" in sitemap
assert sql.count("INSERT OR IGNORE INTO articles") == 1
assert SLUG in sql
assert "DELETE FROM articles" not in sql and "UPDATE articles" not in sql

print("PASS: Stateful AI article 4 accessible SVGs, primary sources, maths, audit counts, caveats, SEO, archive and SQL.")
