"""Draws the category icons in docs/assets/icons from brand/palette.json."""
import subprocess, math
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "brand"))
import palette  # noqa: E402
P = palette.load()
E, C, K, T, G, R, M = (P[k] for k in ("dark", "background", "surface", "primary", "highlight", "alert", "muted"))
BORDER = P["border"]
def rays(cx,cy,r1,r2,n,col,w):
    s=''
    for i in range(n):
        a=2*math.pi*i/n
        s+=f'<line x1="{cx+r1*math.cos(a):.1f}" y1="{cy+r1*math.sin(a):.1f}" x2="{cx+r2*math.cos(a):.1f}" y2="{cy+r2*math.sin(a):.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    return s
def star(cx,cy,ro,ri,col,n=5,rot=-90):
    p=[]
    for i in range(2*n):
        r=ro if i%2==0 else ri; a=math.radians(rot+180*i/n)
        p.append(f'{cx+r*math.cos(a):.1f},{cy+r*math.sin(a):.1f}')
    return f'<polygon points="{" ".join(p)}" fill="{col}"/>'
def sparkle(cx,cy,r,col):
    return f'<path d="M{cx},{cy-r} Q{cx},{cy} {cx+r},{cy} Q{cx},{cy} {cx},{cy+r} Q{cx},{cy} {cx-r},{cy} Q{cx},{cy} {cx},{cy-r}Z" fill="{col}"/>'
heart=lambda cx,cy,s,col: f'<path transform="translate({cx},{cy}) scale({s})" d="M0,30 C-60,-10 -40,-60 0,-30 C40,-60 60,-10 0,30Z" fill="{col}"/>'
note=lambda x,y,s,col: f'<g transform="translate({x},{y}) scale({s})" fill="{col}"><ellipse cx="0" cy="0" rx="22" ry="16" transform="rotate(-20)"/><rect x="16" y="-110" width="9" height="108"/><path d="M25,-110 q35,15 30,55 q-8,-25 -30,-30z"/></g>'
def planet(cx,cy,r,body,ring):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{r*1.75}" ry="{r*0.45}" fill="none" stroke="{ring}" stroke-width="{r*0.16}" transform="rotate(-18 {cx} {cy})"/>'
      f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{body}"/>'
      f'<path d="M{cx-r*1.68},{cy+r*0.05} A{r*1.75},{r*0.45} 0 0 0 {cx+r*1.68},{cy-r*0.05}" fill="none" stroke="{ring}" stroke-width="{r*0.16}" transform="rotate(-18 {cx} {cy})"/>')
I={}
I['Philippine History']=(R, f'<circle cx="256" cy="256" r="62" fill="{C}"/>'+rays(256,256,82,140,8,C,26)+star(256,256,26,11,R))
I['Science']=(T, ''.join(f'<ellipse cx="256" cy="256" rx="140" ry="52" fill="none" stroke="{C}" stroke-width="18" transform="rotate({a} 256 256)"/>' for a in (0,60,120))+f'<circle cx="256" cy="256" r="28" fill="{G}"/>')
I['Food & Drink']=(G, f'<path d="M126,250 h260 a130,120 0 0 1 -260,0z" fill="{C}"/><rect x="186" y="360" width="140" height="20" rx="10" fill="{C}"/>'+''.join(f'<path d="M{x},220 q-22,-30 0,-60 q22,-30 0,-60" fill="none" stroke="{C}" stroke-width="16" stroke-linecap="round"/>' for x in (206,256,306)))
I['Pop Culture']=(R, star(250,266,130,56,C)+sparkle(370,150,40,G)+sparkle(140,140,26,G))
I['Technology']=(E, f'<rect x="166" y="166" width="180" height="180" rx="22" fill="{C}"/><rect x="206" y="206" width="100" height="100" rx="10" fill="{T}"/>'+''.join(f'<rect x="{x}" y="118" width="16" height="48" rx="6" fill="{C}"/><rect x="{x}" y="346" width="16" height="48" rx="6" fill="{C}"/><rect x="118" y="{x}" width="48" height="16" rx="6" fill="{C}"/><rect x="346" y="{x}" width="48" height="16" rx="6" fill="{C}"/>' for x in (196,248,300)))
I['Borongan & Beyond']=(T, f'<path d="M100,350 q39,-24 78,0 t78,0 t78,0 t78,0 v60 h-312z" fill="{C}"/><path d="M262,346 q-6,-120 28,-200" fill="none" stroke="{G}" stroke-width="22" stroke-linecap="round"/>'+''.join(f'<path d="M290,146 q{dx},{dy} {ex},{ey}" fill="none" stroke="{C}" stroke-width="22" stroke-linecap="round"/>' for dx,dy,ex,ey in ((-40,-50,-110,-10),(40,-60,110,0),(-20,-60,-60,-90),(30,-70,60,-80),(-50,0,-90,60),(50,0,90,60)))+f'<circle cx="372" cy="150" r="30" fill="{G}"/>')
I['K-Pop & Kilig']=(R, f'<circle cx="220" cy="180" r="62" fill="{C}"/><path d="M258,226 l110,150 a16,16 0 0 1 -26,18 l-128,-136z" fill="{C}"/>'+heart(360,180,1.25,G)+sparkle(140,330,28,G))
I['Marites to Mars']=(E, f'<path d="M120,140 h200 a30,30 0 0 1 30,30 v100 a30,30 0 0 1 -30,30 h-120 l-50,44 v-44 h-30 a30,30 0 0 1 -30,-30 v-100 a30,30 0 0 1 30,-30z" fill="{C}"/>'+''.join(f'<circle cx="{x}" cy="220" r="16" fill="{E}"/>' for x in (170,220,270))+planet(372,350,46,R,G))
I['Science & Space']=(T, planet(256,262,92,G,C)+star(130,140,22,9,C)+star(390,150,16,7,C)+star(150,390,14,6,C))
I['Movies & Melodies']=(G, f'<rect x="120" y="226" width="220" height="150" rx="14" fill="{C}"/><path d="M120,226 l-6,-60 l218,-34 l8,60z" fill="{E}"/>'+''.join(f'<path d="M{150+i*50},{197-i*8} l40,-6 l-20,-38 l-40,6z" fill="{C}"/>' for i in range(4))+note(330,330,1.15,E))
I['Trends & TikTok']=(R, f'<rect x="166" y="104" width="180" height="304" rx="30" fill="{C}"/><rect x="186" y="140" width="140" height="220" rx="10" fill="{E}"/><path d="M204,320 l40,-50 l30,30 l40,-70" fill="none" stroke="{G}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/><path d="M290,226 h34 v34" fill="none" stroke="{G}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/><circle cx="256" cy="384" r="10" fill="{E}"/>')
I['Sports & Showdowns']=(T, f'<path d="M176,130 h160 v60 a80,80 0 0 1 -160,0z" fill="{G}"/><path d="M176,150 h-40 a40,40 0 0 0 46,60 M336,150 h40 a40,40 0 0 1 -46,60" fill="none" stroke="{G}" stroke-width="16"/><rect x="240" y="266" width="32" height="60" fill="{G}"/><rect x="186" y="326" width="140" height="50" rx="10" fill="{C}"/>'+star(256,186,30,13,C))
I['Food & Flavors']=(R, f'<g fill="{C}"><rect x="186" y="200" width="22" height="200" rx="11"/><path d="M160,120 v80 a37,37 0 0 0 74,0 v-80 h-14 v70 h-12 v-70 h-12 v70 h-12 v-70z"/><rect x="304" y="220" width="22" height="180" rx="11"/><ellipse cx="315" cy="170" rx="38" ry="64"/></g>')
I['Brands & Buzz']=(G, f'<path d="M140,220 h50 l130,-70 v212 l-130,-70 h-50z" fill="{C}"/><rect x="166" y="292" width="40" height="80" rx="12" fill="{C}"/>'+''.join(f'<line x1="350" y1="{y1}" x2="400" y2="{y2}" stroke="{E}" stroke-width="16" stroke-linecap="round"/>' for y1,y2 in ((200,170),(256,256),(312,342))))
I['Logic & Legends']=(E, f'<path d="M150,160 h70 a36,36 0 1 1 72,0 h70 v70 a36,36 0 1 1 0,72 v70 h-70 a36,36 0 1 0 -72,0 h-70 v-70 a36,36 0 1 0 0,-72z" fill="{G}"/>'+star(256,268,40,17,C))
I['Pixels & Pop Culture']=(T, f'<path d="M150,196 h212 a60,60 0 0 1 58,76 l-24,84 a40,40 0 0 1 -70,12 l-30,-42 h-80 l-30,42 a40,40 0 0 1 -70,-12 l-24,-84 a60,60 0 0 1 58,-76z" fill="{C}"/><rect x="176" y="230" width="20" height="60" fill="{E}"/><rect x="156" y="250" width="60" height="20" fill="{E}"/><rect x="318" y="226" width="24" height="24" fill="{R}"/><rect x="346" y="254" width="24" height="24" fill="{G}"/><rect x="290" y="254" width="24" height="24" fill="{G}"/><rect x="318" y="282" width="24" height="24" fill="{R}"/>')
I['History & Headlines']=(R, f'<rect x="130" y="140" width="252" height="232" rx="14" fill="{C}"/><rect x="156" y="168" width="200" height="34" rx="4" fill="{E}"/><rect x="156" y="224" width="90" height="80" rx="4" fill="{G}"/>'+''.join(f'<rect x="262" y="{y}" width="94" height="12" rx="6" fill="{E}"/>' for y in (226,252,278))+''.join(f'<rect x="156" y="{y}" width="200" height="12" rx="6" fill="{E}"/>' for y in (322,346)))
I['General Knowledge']=(G, f'<circle cx="256" cy="220" r="96" fill="{C}"/><path d="M212,290 h88 v40 h-88z" fill="{C}"/><rect x="214" y="338" width="84" height="18" rx="9" fill="{E}"/><rect x="226" y="364" width="60" height="18" rx="9" fill="{E}"/><text x="256" y="262" font-family="DejaVu Serif" font-weight="bold" font-size="120" text-anchor="middle" fill="{G}">?</text>')
I['Geography']=(T, f'<circle cx="256" cy="256" r="130" fill="{C}"/><path d="M180,160 q40,-20 70,10 q10,40 -30,50 q-20,30 10,60 q-20,40 -60,10 q-40,-50 10,-130z M300,150 q60,10 70,70 q-30,-10 -50,20 q-40,10 -40,-40 q0,-30 20,-50z M290,300 q40,-10 60,20 q-20,50 -60,40 q-20,-30 0,-60z" fill="{T}"/>')
I['Music']=(E, note(196,360,1.7,C)+note(320,320,1.4,G))
I['Movies & TV']=(R, f'<rect x="120" y="180" width="272" height="196" rx="24" fill="{C}"/><rect x="146" y="206" width="180" height="144" rx="12" fill="{E}"/><circle cx="360" cy="230" r="12" fill="{E}"/><circle cx="360" cy="270" r="12" fill="{E}"/><path d="M210,178 l-40,-50 M302,178 l40,-50" stroke="{C}" stroke-width="14" stroke-linecap="round"/><path d="M214,240 v76 l64,-38z" fill="{G}"/>')
I['Books & Literature']=(G, f'<path d="M256,180 q-60,-40 -136,-20 v200 q76,-20 136,20z" fill="{C}"/><path d="M256,180 q60,-40 136,-20 v200 q-76,-20 -136,20z" fill="{K}"/>'+''.join(f'<path d="M{a},{y} q{b},-14 {c},{d}" stroke="{G}" stroke-width="10" fill="none" stroke-linecap="round"/>' for a,b,c,d,y in ((146,40,90,8,214),(146,40,90,8,254),(146,40,90,8,294),(278,46,90,-8,222),(278,46,90,-8,262),(278,46,90,-8,302))))
I['Art & Design']=(T, f'<path d="M256,120 a136,128 0 1 0 0,256 c30,0 36,-28 20,-48 c-16,-20 -4,-46 26,-46 h40 a50,50 0 0 0 50,-50 c0,-60 -60,-112 -136,-112z" fill="{C}"/><circle cx="190" cy="200" r="24" fill="{R}"/><circle cx="256" cy="168" r="24" fill="{G}"/><circle cx="322" cy="196" r="24" fill="{T}"/><circle cx="176" cy="276" r="24" fill="{E}"/>')
I['Animals & Nature']=(E, f'<ellipse cx="256" cy="310" rx="70" ry="60" fill="{C}"/>'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="40" fill="{C}" transform="rotate({r} {x} {y})"/>' for x,y,r in ((168,232,-20),(222,178,-8),(292,178,8),(346,232,20)))+f'<path d="M330,120 q60,0 60,70 q-60,0 -60,-70z" fill="{G}"/>')
I['Mythology & Folklore']=(T, f'<circle cx="236" cy="256" r="120" fill="{C}"/><circle cx="290" cy="220" r="110" fill="{T}"/>'+star(352,320,36,15,G)+star(380,180,20,8,C)+sparkle(160,140,24,G))
I['Words & Language']=(R, f'<path d="M120,140 h272 a24,24 0 0 1 24,24 v160 a24,24 0 0 1 -24,24 h-150 l-60,50 v-50 h-62 a24,24 0 0 1 -24,-24 v-160 a24,24 0 0 1 24,-24z" fill="{C}"/><text x="256" y="300" font-family="DejaVu Serif" font-weight="bold" font-size="140" text-anchor="middle" fill="{R}">Aa</text>')
I['Math & Numbers']=(G, f'<g stroke="{C}" stroke-width="26" stroke-linecap="round"><line x1="150" y1="190" x2="230" y2="190"/><line x1="190" y1="150" x2="190" y2="230"/><line x1="290" y1="190" x2="370" y2="190"/><line x1="160" y1="292" x2="220" y2="352"/><line x1="220" y1="292" x2="160" y2="352"/><line x1="290" y1="322" x2="370" y2="322"/></g><circle cx="330" cy="280" r="14" fill="{E}"/><circle cx="330" cy="364" r="14" fill="{E}"/>')
I['Filipino Culture']=(R, f'<path d="M110,300 L256,140 L402,300 q-146,40 -292,0z" fill="{G}"/><path d="M256,140 L200,288 M256,140 L312,288 M256,140 L256,300" stroke="{E}" stroke-width="8" opacity=".35"/><circle cx="256" cy="140" r="16" fill="{E}"/><path d="M190,310 q66,70 132,0" fill="none" stroke="{C}" stroke-width="12"/>')
I['Health & Body']=(T, heart(256,250,2.6,C)+f'<path d="M140,262 h60 l24,-44 l36,90 l26,-62 l16,16 h70" fill="none" stroke="{R}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>')
import re, tempfile
OUT = ROOT / 'docs' / 'assets' / 'icons'
OUT.mkdir(parents=True, exist_ok=True)
names=list(I)
slug=lambda n: re.sub(r'[^a-z0-9]+','-',n.lower().replace('&','and')).strip('-')
tmp = Path(tempfile.mkdtemp())
for n, (bg, g) in I.items():
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512"><circle cx="256" cy="256" r="244" fill="{bg}"/>{g}</svg>'
    (tmp / (slug(n) + '.svg')).write_text(svg)
    subprocess.run(['rsvg-convert', '-w', '512', '-h', '512', str(tmp / (slug(n) + '.svg')), '-o', str(OUT / (slug(n) + '.png'))], check=True)
print(f'Drew {len(I)} icons')
