#!/usr/bin/env python3
"""Check that published text is really on help.zooza.online.

    python3 scripts/verify_live.py content/faq/trials-faq.md="some phrase" ...
    python3 scripts/verify_live.py --wait content/...="phrase"

Why this exists: the URL is NOT the slug and NOT the folder. Docusaurus puts an
article under its own area, so `content/guides/dynamic-tags.md` is served at
/communication/dynamic-tags/ and `content/reference/programme-settings.md` at
/programmes/programme-settings-reference/. Guessing it by hand produced false
"missing" reports two weeks running, each time sending somebody to look for a
deploy problem that did not exist.

So the URL is derived from the built output in build/exports/docusaurus/dist,
which is the same thing that gets deployed. Run a build first.

--wait polls until the first phrase appears, for deploys that are still landing.
"""

import os
import re
import ssl
import sys
import time
import urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DIST = os.path.join(ROOT, "build", "exports", "docusaurus", "dist")
BASE = "https://help.zooza.online"

# Some Python builds on macOS have no usable CA bundle, which fails every
# request and looks exactly like a dead site. Checking published public text
# does not need certificate verification, so do not let it stop the check.
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE


def slug_of(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        head = f.read(2000)
    m = re.search(r'^slug:\s*"?([^"\n]+)"?', head, re.M)
    return m.group(1).strip() if m else os.path.basename(path)[:-3]


def url_for(path):
    """The live URL, read off the built site rather than guessed."""
    slug = slug_of(path)
    for area in sorted(os.listdir(DIST)):
        candidate = os.path.join(DIST, area, slug, "index.html")
        if os.path.isfile(candidate):
            return f"{BASE}/{area}/{slug}/"
    return None


def page_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": "zooza-help-verify"})
    raw = urllib.request.urlopen(req, timeout=30, context=CTX).read().decode("utf-8", "replace")
    txt = re.sub(r"<[^>]+>", " ", raw)
    for a, b in (("&amp;", "&"), ("&#x27;", "'"), ("&quot;", '"'), ("&nbsp;", " ")):
        txt = txt.replace(a, b)
    return re.sub(r"\s+", " ", txt)


def main():
    args = [a for a in sys.argv[1:] if a != "--wait"]
    wait = "--wait" in sys.argv[1:]

    pairs = []
    for arg in args:
        path, _, needle = arg.partition("=")
        if not needle:
            sys.exit(f"expected content/path.md=\"phrase\", got: {arg}")
        url = url_for(path)
        if url is None:
            sys.exit(f"{path}: not in {DIST} — run the Docusaurus build first")
        pairs.append((path, url, needle))

    if wait and pairs:
        _, url, needle = pairs[0]
        for attempt in range(14):
            try:
                if needle.lower() in page_text(url).lower():
                    print(f"deploy landed after {attempt * 30}s")
                    break
            except Exception:
                pass
            time.sleep(30)
        else:
            print("gave up waiting for the deploy; checking anyway")

    bad = 0
    for path, url, needle in pairs:
        try:
            found = needle.lower() in page_text(url).lower()
        except Exception as e:
            print(f"ERR  {url}  ({e})")
            bad += 1
            continue
        print(f"{'OK  ' if found else 'MISS'} {url} | {needle}")
        bad += 0 if found else 1

    print(f"\n{len(pairs) - bad} of {len(pairs)} found")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
