import json,base64
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    p=b.new_page(viewport={'width':1000,'height':800})
    p.on('pageerror',lambda e:print('err',e))
    p.on('console',lambda m:print('size',m.text));p.goto('http://localhost:8080/examples/deck.html'); p.wait_for_timeout(3000)
    r=p.evaluate("""async()=>{const pk=document.getElementById('pocket');pk.style.cssText='position:fixed;left:0;top:0;width:466px;height:466px;z-index:99';
      pk.setState&&pk.setState({pose:'rest',mode:'idle'});
      pk.setGlass&&pk.setGlass({capture:false,wifi:'on',link:'on',batt:76,charging:true});
      await new Promise(r=>setTimeout(r,3500));
      const i=pk.snapshot();const c=document.createElement('canvas');c.width=i.width;c.height=i.height;c.getContext('2d').putImageData(i,0,0);return c.toDataURL('image/png');}""")
    open('parity/mock.png','wb').write(base64.b64decode(r.split(',')[1]))
    b.close()
