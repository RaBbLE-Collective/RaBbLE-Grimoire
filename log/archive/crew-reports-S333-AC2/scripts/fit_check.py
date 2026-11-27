"""Load the Pocket companion locally with #app unhidden; report page scroll and column overflow per viewport."""
import functools, http.server, threading, sys
from playwright.sync_api import sync_playwright
ROOT = "/home/rabble/RaBbLE-Collective/RaBbLE-Pocket/companion-app/web/public"
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{srv.server_address[1]}/"
VIEWS = [(1920, 960), (1440, 800), (1366, 640), (1080, 1800), (1200, 1820), (390, 800)]
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h in VIEWS:
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.route("**/api/**", lambda r: r.fulfill(status=200, json={}))
        pg.route("**/firmware/manifest.json", lambda r: r.fulfill(path=ROOT + "/../firmware-manifest.json"))
        pg.goto(url, wait_until="networkidle")
        pg.evaluate("""() => { document.getElementById('gate').hidden = true; document.getElementById('app').hidden = false;
          document.getElementById('noSerial').hidden = true;
          for (let i = 0; i < 40; i++) document.getElementById('log').textContent += 'line ' + i + '\\n'; }""")
        r = pg.evaluate("""() => ({ page: document.documentElement.scrollHeight - innerHeight,
          cols: [...document.querySelectorAll('.pk-col')].map(c => c.scrollHeight - c.clientHeight) })""")
        pg.screenshot(path=f"/tmp/rabble-s334/shots/{w}x{h}.png")
        print(f"{w}x{h}: page overflow {r['page']}px, column overflow {r['cols']}")
    b.close()
