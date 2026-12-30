"""Checks the course for mistakes that are easy to miss.

    python3 scripts/check.py            checks the files in this repo
    python3 scripts/check.py --outside  checks the links to other websites

It needs Python 3.9 or newer and nothing else.
"""

import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTS = ["Core idea", "Builder analogy", "Worked example", "Exercise", "Best resource"]
LINK = re.compile(r"\]\(\s*<?([^)\s>]+)>?[^)]*\)")
HTML_LINK = re.compile(r'(?:href|src|srcset)="([^"]+)"')


def without_code(text):
    text = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
    return re.sub(r"`[^`\n]*`", "", text)


def links_in(text):
    text = without_code(text)
    return LINK.findall(text) + HTML_LINK.findall(text)


def anchors(path):
    """The ids GitHub gives to the headings in a Markdown file."""
    found = {}
    ids = set()
    text = re.sub(r"^```.*?^```", "", path.read_text(encoding="utf-8"), flags=re.S | re.M)
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*#*$", text, flags=re.M):
        heading = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
        slug = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        count = found.get(slug, 0)
        found[slug] = count + 1
        ids.add(f"{slug}-{count}" if count else slug)
    return ids


def check_lesson(path):
    text = path.read_text(encoding="utf-8")
    headings = re.findall(r"^## +(.+?)\s*$", without_code(text), flags=re.M)
    if headings != PARTS:
        yield f"needs exactly these parts, in this order: {', '.join(PARTS)}. It has: {', '.join(headings) or 'none'}"
        return
    pieces = re.split(r"^## +.+$", text, flags=re.M)[1:]
    for name, piece in zip(PARTS, pieces):
        if not piece.strip():
            yield f'"{name}" is empty'
    resources = re.findall(r"^\*\*\[", pieces[4], flags=re.M)
    if len(resources) != 1:
        yield f'"Best resource" needs exactly one resource, as a bold link at the start of a line. It has {len(resources)}'


def check_links(path):
    for link in links_in(path.read_text(encoding="utf-8")):
        if re.match(r"[a-z][a-z0-9+.-]*:|//", link, flags=re.I):
            continue
        name, _, anchor = link.partition("#")
        target = (path.parent / urllib.parse.unquote(name)).resolve() if name else path
        if not target.exists():
            yield f"links to {link}, which doesn't exist"
        elif anchor and target.suffix == ".md" and anchor not in anchors(target):
            yield f"links to {link}, but that page has no such heading"


def check_listings(pages):
    """Every page needs one entry in _data/pages.yml, and every entry a page."""
    where = "_data/pages.yml"
    text = (ROOT / where).read_text(encoding="utf-8")
    listed = []
    for entry in re.split(r"^- path:", text, flags=re.M)[1:]:
        path = entry.splitlines()[0].strip().strip("\"'")
        listed.append(path)
        if not (ROOT / path).is_file():
            yield where, f"lists {path}, which doesn't exist"
        for field, limit in (("title", 60), ("description", 160)):
            match = re.search(rf'^  {field}: *"(.*)" *$', entry, flags=re.M)
            if not match or not match.group(1).strip():
                yield where, f'{path} needs a {field}, inside "double quotes"'
            elif len(match.group(1)) > limit:
                yield where, f"the {field} for {path} is {len(match.group(1))} characters. Keep it to {limit}"
    for path in sorted(set(listed)):
        if listed.count(path) > 1:
            yield where, f"lists {path} more than once"
    for page in pages:
        if page not in listed:
            yield where, f"has no entry for {page}, so search engines get no description of it"


def check_repo():
    problems = []
    files = sorted(p for p in ROOT.rglob("*.md") if not {".git", "node_modules", "vendor", "_site"} & set(p.relative_to(ROOT).parts))
    lessons = [p for p in files if p.relative_to(ROOT).parts[0] == "weeks" and p.name != "README.md"]
    if not lessons:
        problems.append(("weeks", "has no lessons in it"))
    for path in files:
        name = path.relative_to(ROOT).as_posix()
        if not name.startswith("templates/"):
            problems += [(name, p) for p in check_links(path)]
        if name.startswith("weeks/"):
            text = path.read_text(encoding="utf-8")
            for note in ("TODO", "not written yet"):
                if note in text:
                    problems.append((name, f'still says "{note}"'))
    for path in lessons:
        problems += [(path.relative_to(ROOT).as_posix(), p) for p in check_lesson(path)]
    pages = ["README.md", "glossary.md", "workbook.md"]
    pages += [p.relative_to(ROOT).as_posix() for p in files if p.relative_to(ROOT).parts[0] == "weeks"]
    problems += check_listings(pages)
    # The workbook has to keep up with the lessons.
    workbook = (ROOT / "workbook.md").read_text(encoding="utf-8")
    for path in lessons:
        name = path.relative_to(ROOT).as_posix()
        if f"]({name})" not in workbook:
            problems.append(("workbook.md", f"has no section for {name}"))
    return problems, f"{len(files)} files and {len(lessons)} lessons checked"


def visit(url):
    """Returns "ok", "broken" or "unsure", and the reason."""
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; link-check)"})
    reason = ""
    for attempt in range(3):
        if attempt:
            time.sleep(5 * attempt)
        try:
            with urllib.request.urlopen(request, timeout=20) as reply:
                return "ok", str(reply.status)
        except urllib.error.HTTPError as error:
            if error.code in (404, 410):
                return "broken", f"error {error.code}, page not found"
            reason = f"error {error.code}"
            if error.code < 500 and error.code != 429:
                break
        except (OSError, ValueError) as error:
            reason = str(getattr(error, "reason", error))
    if "Name or service not known" in reason or "certificate" in reason.lower():
        return "broken", reason
    return "unsure", reason


def check_outside():
    pages = {}
    for path in ROOT.glob("**/*.md"):
        name = path.relative_to(ROOT).as_posix()
        if name.startswith(("weeks/", "README", "glossary", "workbook", "CONTRIBUTING")):
            for link in links_in(path.read_text(encoding="utf-8")):
                if link.startswith(("http://", "https://")):
                    pages.setdefault(link.split("#")[0], name)
    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(visit, pages))
    problems = []
    for (url, page), (state, reason) in zip(pages.items(), results):
        if state == "broken":
            problems.append((page, f"{url} is broken: {reason}"))
        elif state == "unsure":
            print(f"Open this one yourself. The site wouldn't answer a script ({reason}): {url} in {page}")
    return problems, f"{len(pages)} outside links checked"


if __name__ == "__main__":
    problems, summary = check_outside() if "--outside" in sys.argv[1:] else check_repo()
    for page, problem in problems:
        print(f"{page}: {problem}")
    print(f"{summary}. {len(problems)} problems found.")
    sys.exit(1 if problems else 0)
