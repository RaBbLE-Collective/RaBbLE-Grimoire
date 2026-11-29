"""Load each site's local files under its real https hostname with its new _headers applied,
in headless Chromium, and report CSP violations and page errors. Outside requests (CDN, fonts,
sCoRE) go to the real network. Usage: python3 csp_check.py"""
import glob
import mimetypes
import os
import re
import sys

from playwright.sync_api import sync_playwright

C = "/home/rabble/RaBbLE-Collective"
SITES = [
    ("dev.joinrabble.world", f"{C}/RaBbLE-World", ["/", "/world/os.html", "/world/RaBbLE-Catalog.html"]),
    ("scribble.joinrabble.world", f"{C}/RaBbLE-ScRiBbLE", ["/"]),
    ("grimoire.joinrabble.world", f"{C}/RaBbLE-Grimoire/gist", ["/"]),
    ("pocket.joinrabble.world", f"{C}/RaBbLE-Pocket/companion-app/web/public", ["/"]),
    ("xperimental.joinrabble.world", f"{C}/RaBbLE-Xperimental/Xperimental-Web", None),
    ("chrysalis.joinrabble.world", f"{C}/RaBbLE-Chrysalis/Chrysalis-Web", None),
]
if len(sys.argv) > 1:
    SITES = [s for s in SITES if any(a in s[0] for a in sys.argv[1:])]


def headers_for(root):
    out = {}
    for line in open(os.path.join(root, "_headers")):
        m = re.match(r"\s+([A-Za-z-]+):\s*(.+)$", line)
        if m:
            out[m.group(1)] = m.group(2).strip()
    return out


def local_file(root, path):
    path = path.split("?")[0].split("#")[0]
    for cand in (path, path + ".html", path.rstrip("/") + "/index.html"):
        f = os.path.normpath(os.path.join(root, cand.lstrip("/")))
        if f.startswith(root) and os.path.isfile(f):
            return f
    return None


total = 0
with sync_playwright() as p:
    browser = p.chromium.launch()
    for host, root, pages in SITES:
        hdrs = headers_for(root)
        if pages is None:
            pages = ["/" + os.path.relpath(f, root) for f in sorted(glob.glob(f"{root}/**/*.html", recursive=True))]
        ctx = browser.new_context(service_workers="block")

        def handle(route, _request, root=root, hdrs=hdrs, host=host):
            url = route.request.url
            path = url.split(host, 1)[1] or "/"
            f = local_file(root, path)
            if not f:
                return route.fulfill(status=404, body="not found", headers=hdrs)
            ctype = mimetypes.guess_type(f)[0] or "application/octet-stream"
            route.fulfill(status=200, body=open(f, "rb").read(), headers={**hdrs, "content-type": ctype})

        ctx.route(re.compile(rf"^https://{re.escape(host)}/.*"), handle)
        for path in pages:
            page = ctx.new_page()
            problems = []
            page.on("console", lambda m, pr=problems: pr.append("console: " + m.text[:230])
                    if ("Content Security Policy" in m.text or "Refused" in m.text) else None)
            page.on("pageerror", lambda e, pr=problems: pr.append("pageerror: " + str(e)[:230]))
            try:
                page.goto(f"https://{host}{path}", wait_until="load", timeout=20000)
                page.wait_for_timeout(3500)
            except Exception as e:
                problems.append("load: " + str(e)[:200])
            total += len(problems)
            print(f"{'OK ' if not problems else 'BAD'} {host}{path}")
            for pr in dict.fromkeys(problems):
                print("     ", pr)
            page.close()
        ctx.close()
    browser.close()
print("problems:", total)
