"""Check paired content and local navigation. Run from any working directory."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def read(path):
    return path.read_text(encoding="utf-8")


def links(text):
    return re.findall(r'(?:\]\(|(?:href|src)=")([^)"\n]+)', text)


def check_links(page):
    for url in links(read(page)):
        if url.startswith(("https://", "http://")):
            continue
        name, _, fragment = url.partition("#")
        dest = page.parent / name if name else page
        require(dest.exists(), f"{page}: missing {url}")
        if fragment:
            require(f'id="{fragment}"' in read(dest), f"{page}: missing anchor {url}")


def check_pair(page):
    cn = page.with_suffix(".zh-CN.md")
    require(page.is_file() and cn.is_file(), f"Missing translation pair for {page}")
    en_text, cn_text = read(page), read(cn)
    require(cn.name in links(en_text) and page.name in links(cn_text),
            f"Missing language switch in {page}")
    require(re.search(r"[A-Za-z]{4,}", en_text) and re.search(r"[\u4e00-\u9fff]", cn_text),
            f"Check language content in {page}")
    for pattern in (r"^\[\d\d \d\d:\d\d\]", r"#\d+", r"https://[^)\s]+"):
        def identifiers(text):
            return set(re.findall(pattern, text, re.M))
        require(identifiers(en_text) == identifiers(cn_text), f"Check IDs or sources in {page}")
    check_links(page)
    check_links(cn)


def main():
    pages = {ROOT / "README.md"}
    for section in ("examples", "evals"):
        for page in (ROOT / section).rglob("*.md"):
            pages.add(page.with_name(page.name.replace(".zh-CN.md", ".md")))
    for skill in (ROOT / "skills").iterdir():
        if not skill.is_dir():
            continue
        pages.add(skill / "SKILL.md")
        for name in ("openai.yaml", "openai.zh-CN.yaml"):
            meta = skill / "agents" / name
            require(meta.is_file() and "$" + skill.name in read(meta), f"Check {meta}")
    skills = ROOT / "skills"
    finder = skills / "workplace-skill-finder"
    targets = {p.parent.name for p in skills.glob("*/SKILL.md") if p.parent != finder}
    for guide in (finder / "SKILL.md", finder / "SKILL.zh-CN.md"):
        routes = re.findall(r"^\| .*?\| \$([a-z0-9-]+) \|$", read(guide), re.M)
        require(sorted(routes) == sorted(targets),
                f"{guide}: list each other skill exactly once, check {set(routes) ^ targets}")
    for page in sorted(pages):
        check_pair(page)
    check_links(ROOT / "AGENTS.md")
    comics = ROOT / "comics"
    names = {p.name for p in comics.glob("*.png")}
    require(names == {p.name for p in (comics / "en").glob("*.png")}, "Unpaired comic")
    for badge in (ROOT / "assets").glob("*.svg"):
        ET.parse(badge)
    print(f"OK: {len(pages)} page pairs, {len(names)} comic pairs, local links and badges")


if __name__ == "__main__":
    main()
