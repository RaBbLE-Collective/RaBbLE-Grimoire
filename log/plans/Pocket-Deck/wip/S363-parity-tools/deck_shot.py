import sys,json
from playwright.sync_api import sync_playwright
MAN=json.load(open('/home/rabble/RaBbLE-Collective/RaBbLE-Pocket/companion-app/web/firmware-manifest.json'))
with sync_playwright() as pw:
    b=pw.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    p=b.new_page(viewport={'width':1440,'height':900})
    p.on('pageerror',lambda e:print('err',e))
    p.route('**/api/me',lambda r:r.fulfill(json={'username':'mark'}))
    p.route('**/api/session',lambda r:r.fulfill(json={'unlocked':True}))
    p.route('**/api/devices',lambda r:r.fulfill(json={'devices':[{'id':'d1','label':'RaBbLE-Pocket-5EB8','fw':'0.1.4','last_seen':'2026-11-23T20:00:00Z','fp':'7414db4a8499'}],'limit':3}))
    p.route('**/firmware/manifest.json',lambda r:r.fulfill(json=MAN))
    p.goto('http://localhost:8799/?nebula=local'); p.wait_for_timeout(5000)
    for t in ['Home','Settings','Manage','Apps','Captures']:
        p.click(f'text="{t}"',timeout=3000); p.wait_for_timeout(1200)
        p.screenshot(path=f'parity/deck_{t}.png')
    b.close()
