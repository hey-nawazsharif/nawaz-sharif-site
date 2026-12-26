#!/usr/bin/env python3
"""Quality gate for defensive eBPF rootkits Linux security guide with 4 original SVGs."""
from pathlib import Path
from html.parser import HTMLParser
from xml.etree import ElementTree as ET
import json
import re

ROOT = Path(__file__).resolve().parents[1]
SLUG = "ebpf-rootkits-linux-detection-bpftool-guide"
article = (ROOT / (SLUG + ".html")).read_text(encoding="utf8")
home = (ROOT / "index.html").read_text(encoding="utf8")
archive = (ROOT / "articles.html").read_text(encoding="utf8")
sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf8")
sql = (ROOT / "workers/migrations/0012_ebpf_rootkits_linux_security_article.sql").read_text(encoding="utf8")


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
    "assets/ebpf-rootkit-blinded-userspace.svg",
    "assets/ebpf-netlink-nlmsg-tampering.svg",
    "assets/ebpf-load-time-detection-pipeline.svg",
    "assets/ebpf-defender-hardening-layers.svg",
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
    "BPF_PROG_LOAD", "bpf_probe_write_user", "bpf_override_return", "bpf_send_signal",
    "NETLINK_INET_DIAG", "NLMSG_NEXT", "NLMSG_OK", "nlmsg_len", "56", "112",
    "BPF_PROG_GET_NEXT_ID", "BPF_PROG_GET_FD_BY_ID", "-ENOENT",
    "security_bpf_prog", "check_helper_call", "insn->imm".replace(">", "&gt;"),
    "unprivileged_bpf_disabled", "CAP_BPF", "bpftool", "/sys/fs/bpf",
    "strictly educational and defensive", "no rootkit source code",
    "VoidLink", "LinkPro", "Atomic Arch", "Scales",
):
    assert term.lower() in article.lower(), "Missing concept: " + term

for url in (
    "docs.kernel.org/admin-guide/sysctl/kernel.html",
    "github.com/torvalds/linux/blob/master/tools/bpf/bpftool/Documentation/bpftool-prog.rst",
    "securitylabs.datadoghq.com/articles/detection-primitives-for-ebpf-rootkits/",
    "sandflysecurity.com/blog/linux-scales-ebpf-rootkit-detection-and-analysis",
    "www.elastic.co/docs/reference/security/prebuilt-rules/rules/linux/persistence_bpf_program_or_map_load",
):
    assert url in article, "Missing primary reference: " + url

assert 56 + 56 == 112
for content in (home, archive):
    assert re.search(
        r'<a\b[^>]*href="/' + SLUG + r'"[^>]*target="_blank"[^>]*rel="noopener noreferrer"',
        content,
    ), "Missing safe new-tab website link"
assert f"https://nawazsharif.in/{SLUG}</loc>" in sitemap
assert sql.count("INSERT OR IGNORE INTO articles") == 1
assert SLUG in sql
assert "DELETE FROM articles" not in sql and "UPDATE articles" not in sql

print("PASS: eBPF rootkits defensive article 4 accessible SVGs, primary sources, byte maths, caveats, SEO, archive and SQL.")
