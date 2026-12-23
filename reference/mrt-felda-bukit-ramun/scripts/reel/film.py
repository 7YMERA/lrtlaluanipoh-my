import sys,base64,time,http.server,threading,functools,socketserver,os
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=socketserver.TCPServer(('127.0.0.1',0),functools.partial(Q,directory='reel')); threading.Thread(target=srv.serve_forever,daemon=True).start()
fr=eval(sys.argv[1]); os.makedirs('reel/f',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':1080,'height':1920}); g.set_default_timeout(300000)
    g.on('console',lambda m:print('C',m.text[:300],flush=True)); g.on('pageerror',lambda e:print('E',e,flush=True)); g.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html'); g.wait_for_function('window.ready')
    for i in fr:
        t=time.time(); d=g.evaluate('t=>draw(t)',i/30); open(f'reel/f/{i:04d}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
        if i%30==0: print(i,'%.1fs'%(time.time()-t),flush=True)
