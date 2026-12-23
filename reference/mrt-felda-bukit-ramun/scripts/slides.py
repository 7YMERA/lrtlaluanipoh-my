import json,sys,os
from playwright.sync_api import sync_playwright
m=json.load(open('map.json')); O='file://'+os.path.abspath('out')+'/'
def line(i,dark=False):
    a='#fff3d6' if dark else '#0b3f33'; s=f'<svg class="ln" width="936" height="44" viewBox="0 0 936 44"><path d="M24 22H912" stroke="{a}" stroke-width="7" stroke-linecap="round"/>'
    for k in range(10):
        x=24+k*888/9; s+=f'<circle cx="{x}" cy="22" r="{17 if k==i else 9}" fill="{"#ee7a22" if k==i else ("#0b3f33" if dark else "#fff6e2")}" stroke="{a}" stroke-width="5"/>'
    return s+'</svg>'
tag='<div class="tag">CONCEPT • tak wujud (lagi)</div>'
def pic(i,f,h,p,y='50%'): return f'<div class="im" style="background-image:url({O}{f});background-position:50% {y}"></div>{tag}<div class="pan"><h2>{h}</h2><p>{p}</p></div>{line(i)}'
X,Y=map(float,m['KL']); A,B=map(float,m['FBR'])
S=[
f'<div class="full" style="background-image:url({O}hero.png)"></div>{tag}<div style="position:absolute;left:64px;top:152px;color:#0b3f33"><div style="font:700 46px Inter">Next station:</div><h1 style="font-size:84px;white-space:nowrap">Felda Bukit Ramun.</h1></div>',
pic(1,'s2.png','Selalunya tren pergi tempat yang dah sibuk.','Tempat lain? Sila tunggu.'),
f'''<div class="full" style="background:#0f5b46"></div><svg style="position:absolute;left:0;top:0" width="1080" height="1350"><g transform="translate(150,196)"><path d="{m['Thailand']}{m['Indonesia']}{m['Singapore']}" fill="#1a6b54"/><path d="{m['Malaysia']}" fill="#fff3d6"/>
<path d="M{X} {Y}L{A} {B}" stroke="#ee7a22" stroke-width="11" stroke-dasharray="4 22" stroke-linecap="round"/><circle cx="{X}" cy="{Y}" r="15" fill="#fff" stroke="#0b3f33" stroke-width="7"/><circle cx="{A}" cy="{B}" r="23" fill="#ee7a22" stroke="#0b3f33" stroke-width="7"/>
<text x="{X+30}" y="{Y-14}" font="" style="font:900 44px 'Archivo Black'" fill="#0b3f33">KL</text></g></svg>{tag}
<div style="position:absolute;right:72px;top:176px;text-align:right;color:#fff3d6"><h2 style="color:#fff3d6;font-size:66px">Kat mana<br>tu?</h2></div>
<div style="position:absolute;left:72px;top:918px;color:#fff3d6;width:520px"><h2 style="color:#ffb469;font-size:60px">Kota Tinggi, Johor</h2><p style="color:#fff3d6;font-size:40px">±273 km dari KL (garis lurus)</p><p style="color:#cfe0cf;font-size:28px;font-weight:500">Peta lukisan, kedudukan lebih kurang.</p></div>{line(2,1)}''',
pic(3,'s4.png','Stesen moden, tengah ladang sawit.','Bumbung ikut bentuk pelepah.'),
pic(4,'s5.png','Park &amp; Ride untuk semua.','Motor, lori, lembu.'),
pic(5,'s6.png','Pakcik dah sampai. Nanas pun ada.','Tren je belum.'),
pic(6,'s7.png','Next train: 999 minit.','Sempat balik minum teh dulu.'),
pic(7,'s8.png','Masalah dia: ±RM145 bilion.','Kalau tarik MRT dari KL. Anggaran kasar je. Bayar guna sawit boleh?'),
f'''<div class="full" style="background:#fff6e2"></div>{tag}<div style="position:absolute;left:72px;top:176px;width:936px"><h2 style="font-size:76px">Quick facts</h2>'''+''.join(f'<div class="f"><b>{a}</b><span>{b}</span><i>{c}</i></div>' for a,b,c in (
 ('Betul','Felda Bukit Ramun memang wujud, kat Kota Tinggi.','Sumber: felda.gov.my'),
 ('Betul','2023: peneroka mula cuba tanam nanas celah sawit.','Sumber: Utusan Malaysia, 7 Jun 2023'),
 ('Kira-kira','MRT Putrajaya RM30.53 bilion, 57.7 km. Kita darab ikut 273 km.','Sumber: Bernama. Kadar bandar, ada terowong, jadi kasar sangat.'),
 ('Tak betul','Stesen ni.','Sumber: imaginasi')))+f'</div>{line(8)}',
f'''<div class="full" style="background-image:url({O}sek.png)"></div>{tag}<div style="position:absolute;left:64px;top:160px;width:940px"><h1 style="font-size:70px;color:#0b3f33">Kalau boleh letak satu stesen, kat mana?</h1><p style="font-size:42px">Komen tempat korang.</p></div>
<div style="position:absolute;left:0;bottom:0;width:1080px;height:250px;background:#0b3f33"></div><div style="position:absolute;left:72px;bottom:112px;color:#fff3d6"><div style="font:700 36px Inter">Okay, but seriously...</div><div style="font:400 66px/1.1 'Archivo Black'">KTM Selat. <span style="color:#ffb469">Next post.</span></div></div>{line(9,1)}''']
css='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#fff6e2;font-family:Inter}
.im{position:absolute;left:0;top:0;width:1080px;height:900px;background-size:cover}.full{position:absolute;inset:0;background-size:cover;background-position:50% 50%}
.tag{position:absolute;left:64px;top:64px;height:62px;line-height:62px;padding:0 24px;border-radius:31px;background:#0b3f33;color:#fff3d6;font:400 32px/62px 'Archivo Black'}
.pan{position:absolute;left:72px;top:944px;width:936px}h1,h2{font-family:'Archivo Black';font-weight:400;line-height:1.08;letter-spacing:-.015em;color:#0b3f33;text-wrap:balance}h2{font-size:68px}p{font-size:42px;line-height:1.3;color:#22473d;margin-top:18px;font-weight:600}
.ln{position:absolute;left:72px;bottom:44px}.f{margin-top:46px;padding-left:250px;position:relative}.f b{position:absolute;left:0;top:4px;font:400 34px 'Archivo Black';color:#b8470f}.f span{display:block;font-size:42px;line-height:1.25;font-weight:700;color:#0b3f33}.f i{display:block;font-style:normal;font-size:28px;line-height:1.35;color:#4b655c;margin-top:8px;font-weight:500}'''
os.makedirs('final',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']); g=b.new_page(viewport={'width':1080,'height':1350})
    for i in (eval(sys.argv[1]) if len(sys.argv)>1 else range(10)):
        open('s.html','w').write(f'<meta charset=utf8><style>{css}</style><body>{S[i]}'); g.goto('file://'+os.path.abspath('s.html')); g.wait_for_timeout(250); g.screenshot(path=f'final/post1_{i+1:02d}.jpg',type='jpeg',quality=94)
