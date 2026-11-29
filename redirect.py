"""Send readers of this old site to the same page on toneeraj.github.io.

Runs in the Pages workflow after render.py. render.py, posts/ and how a
new post is added are unchanged: this only edits the HTML in build/.

Each page in build/ gets a small script in its <head>. The script checks
that the matching page exists on the main site, then replaces the address
with it. If that page is not there yet (the main site rebuilds every hour),
the old page simply shows as before, so no link ever lands on a 404.
"""
import pathlib
import re

NEW_BASE = "/inner-excellence/"  # the section's address on the main site
BUILD = pathlib.Path(__file__).parent / "build"
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}-")
SECTION_PAGES = {"index", "about"}  # pages that map to the section index

SNIPPET = """<link rel="canonical" href="https://toneeraj.github.io{new}">
<script>(function(){{var n="{new}",d=document.documentElement;d.style.visibility="hidden";
var show=function(){{d.style.visibility=""}};setTimeout(show,2500);
fetch(n,{{method:"HEAD"}}).then(function(r){{if(r.ok){{location.replace(n+location.search+location.hash)}}else{{show()}}}},show)}})();</script>
"""


def new_address(stem):
    if stem in SECTION_PAGES:
        return NEW_BASE
    return NEW_BASE + DATE.sub("", stem) + "/"


def main():
    pages = sorted(BUILD.glob("*.html"))
    for page in pages:
        html = page.read_text(encoding="utf-8")
        if 'rel="canonical"' in html:
            continue
        snippet = SNIPPET.format(new=new_address(page.stem))
        html, count = re.subn(r"<head[^>]*>", lambda m: m.group(0) + "\n" + snippet, html, count=1)
        if not count:
            raise SystemExit(f"{page.name}: no <head> to add the redirect to")
        page.write_text(html, encoding="utf-8")
    print(f"{len(pages)} page(s) now point at the main site under {NEW_BASE}")


if __name__ == "__main__":
    main()
