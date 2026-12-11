"""Turn every page of this old site into a short redirect to toneeraj.com.

Runs in the Pages workflow after render.py. render.py, posts/ and how a
new post is added are unchanged: this only rewrites the HTML in build/.

Since 2026-12-11 the daily essays are raw material, not published pages.
toneeraj.com/inner-excellence/ shows illustrated guides instead, each built
from one or two essays that Neeraj has read and practiced. So no page here
shows an essay any more: each one is replaced by a small page that sends the
reader to the section, or to the guide that replaced that essay. The essays
themselves stay in posts/.
"""
import html
import pathlib
import re

SITE = "https://toneeraj.com"
SECTION = "/inner-excellence/"
BUILD = pathlib.Path(__file__).parent / "build"
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}-")

# Essays folded into a guide send readers to that guide instead of the section page.
GUIDES = {
    "movement-let-us-tell-ourselves-something-we-can-do": "/inner-excellence/do-your-part-then-let-go/",
    "p4-let-us-not-add-the-receipt": "/inner-excellence/do-your-part-then-let-go/",
}

STUB = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Moved to toneeraj.com</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0;url={url}">
<script>location.replace({js});</script>
</head><body><p>This page has moved to <a href="{url}">{url}</a>.</p></body></html>
"""


def new_address(stem):
    return SITE + GUIDES.get(DATE.sub("", stem), SECTION)


def main():
    pages = sorted(BUILD.glob("*.html"))
    for page in pages:
        url = new_address(page.stem)
        page.write_text(STUB.format(url=html.escape(url), js='"' + url + '"'), encoding="utf-8")
    # Styles, scripts and images are not needed by the redirect pages.
    for extra in BUILD.iterdir():
        if extra.is_file() and extra.suffix != ".html":
            extra.unlink()
    print(f"{len(pages)} page(s) now redirect to {SITE}{SECTION}")


if __name__ == "__main__":
    main()
