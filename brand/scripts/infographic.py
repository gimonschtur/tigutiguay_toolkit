"""Draws docs/assets/toolkit-at-a-glance.png from brand/palette.json."""
import subprocess
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "brand"))
import palette  # noqa: E402
P = palette.load()
E, C, K, T, G, R, M = (P[k] for k in ("dark", "background", "surface", "primary", "highlight", "alert", "muted"))
BORDER = P["border"]
D='font-family="Fraunces" font-weight="800"'
B=lambda w: f'font-family="Manrope ExtraLight, Manrope" font-weight="{w}"'
W,H=1600,760

def person(x,y,c):
    return f'<circle cx="{x}" cy="{y-6}" r="6" fill="{c}"/><path d="M{x-10},{y+12} a10,9 0 0 1 20,0z" fill="{c}"/>'
def laptop(x,y,c):
    return f'<rect x="{x-12}" y="{y-10}" width="24" height="16" rx="2" fill="none" stroke="{c}" stroke-width="3"/><rect x="{x-16}" y="{y+8}" width="32" height="4" rx="2" fill="{c}"/>'
def phone(x,y,c):
    return f'<rect x="{x-8}" y="{y-13}" width="16" height="26" rx="3" fill="none" stroke="{c}" stroke-width="3"/><circle cx="{x}" cy="{y+8}" r="1.6" fill="{c}"/>'
def projector(x,y,c):
    return f'<rect x="{x-15}" y="{y-8}" width="30" height="16" rx="3" fill="none" stroke="{c}" stroke-width="3"/><circle cx="{x+5}" cy="{y}" r="4" fill="{c}"/>'

def icon_deck(cx,cy):
    return (f'<rect x="{cx-30}" y="{cy-30}" width="54" height="38" rx="5" fill="{C}" opacity=".55"/>'
            f'<rect x="{cx-22}" y="{cy-20}" width="54" height="38" rx="5" fill="{C}"/>'
            f'<text x="{cx+5}" y="{cy+10}" {D} font-size="30" text-anchor="middle" fill="{T}">?</text>'
            f'<rect x="{cx-22}" y="{cy+24}" width="54" height="7" rx="3.5" fill="{C}" opacity=".8"/>')
def icon_score(cx,cy):
    return (f'<rect x="{cx-22}" y="{cy-34}" width="44" height="68" rx="8" fill="{C}"/>'
            f'<rect x="{cx-13}" y="{cy+2}" width="7" height="18" rx="2" fill="{G}"/>'
            f'<rect x="{cx-3.5}" y="{cy-14}" width="7" height="34" rx="2" fill="{G}"/>'
            f'<rect x="{cx+6}" y="{cy-4}" width="7" height="24" rx="2" fill="{G}"/>'
            f'<circle cx="{cx}" cy="{cy-24}" r="2.5" fill="{G}"/>')
def icon_mic(cx,cy):
    return (f'<rect x="{cx-13}" y="{cy-34}" width="26" height="42" rx="13" fill="{C}"/>'
            f'<path d="M{cx-22},{cy-4} a22,22 0 0 0 44,0" fill="none" stroke="{C}" stroke-width="5" stroke-linecap="round"/>'
            f'<rect x="{cx-2.5}" y="{cy+18}" width="5" height="12" fill="{C}"/><rect x="{cx-14}" y="{cy+28}" width="28" height="5" rx="2.5" fill="{C}"/>')

cards=[
 ('Question Bank','& Slides',T,icon_deck,'READY',T,
  [('Writers · Host',person)],[('Laptop',laptop),('Phone',phone)],
  ['Write','Shortlist','Generate']),
 ('Scorekeeper','App',G,icon_score,'READY',T,
  [('Scorekeeper',person)],[('1 phone',phone),('+1 optional',phone)],
  ['Start','Score','Leaderboard']),
 ('Event','Night',R,icon_mic,'GUIDE COMING',R,
  [('Whole team',person)],[('Laptop',laptop),('Projector',projector)],
  ['Set up','Play','Wrap up']),
]
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
   f'<rect width="{W}" height="{H}" fill="{C}"/>',
   f'<text x="80" y="92" {B(800)} font-size="20" letter-spacing="4" fill="{G}">TIGU-TIGUAY TOOLKIT · AT A GLANCE</text>',
   f'<text x="80" y="160" {D} font-size="60" fill="{E}">Three tools. One trivia night.</text>',
   f'<text x="80" y="204" {B(500)} font-size="24" fill="{M}">For organizers and volunteers</text>']
cw,ch,gap,top=460,400,40,250
for i,(n1,n2,col,ic,badge,bcol,who,dev,flow) in enumerate(cards):
    x=80+i*(cw+gap); y=top
    s.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="24" fill="{K}" stroke="{BORDER}" stroke-width="2"/>')
    s.append(f'<clipPath id="c{i}"><rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="24"/></clipPath><rect x="{x}" y="{y}" width="{cw}" height="12" fill="{col}" clip-path="url(#c{i})"/>')
    s.append(f'<circle cx="{x+80}" cy="{y+90}" r="50" fill="{col}"/>'+ic(x+80,y+90))
    s.append(f'<text x="{x+150}" y="{y+82}" {D} font-size="34" fill="{E}">{n1}</text>')
    s.append(f'<text x="{x+150}" y="{y+120}" {D} font-size="34" fill="{E}">{n2.replace("&","&amp;")}</text>')
    bw=len(badge)*10.5+28
    s.append(f'<rect x="{x+cw-bw-24}" y="{y+28}" width="{bw}" height="28" rx="14" fill="{bcol}"/><text x="{x+cw-24-bw/2}" y="{y+47}" {B(800)} font-size="13" letter-spacing="1.5" text-anchor="middle" fill="{K}">{badge}</text>')
    # who / device rows
    for j,(label,items) in enumerate((('WHO',who),('DEVICE',dev))):
        ry=y+185+j*58
        s.append(f'<text x="{x+32}" y="{ry+6}" {B(800)} font-size="13" letter-spacing="2" fill="{M}">{label}</text>')
        cx=x+120
        for txt,g in items:
            off=50 if g is projector else 42; tw=len(txt)*10+off+12
            opt='optional' in txt; fc=M if opt else E
            s.append((f'<rect x="{cx}" y="{ry-20}" width="{tw}" height="40" rx="20" fill="none" stroke="{M}" stroke-width="2" stroke-dasharray="6 5"/>' if opt else f'<rect x="{cx}" y="{ry-20}" width="{tw}" height="40" rx="20" fill="{C}"/>')+g(cx+22,ry,fc)+f'<text x="{cx+off}" y="{ry+7}" {B(700)} font-size="18" fill="{fc}">{txt}</text>')
            cx+=tw+10
    # flow
    fy=y+330; fx=x+32
    s.append(f'<line x1="{x+32}" y1="{y+282}" x2="{x+cw-32}" y2="{y+282}" stroke="{BORDER}" stroke-width="2"/>')
    widths=[len(f)*10.5+30 for f in flow]; spare=(cw-64-sum(widths))/(len(flow)-1)
    for k,f in enumerate(flow):
        w=widths[k]
        s.append(f'<rect x="{fx}" y="{fy-22}" width="{w}" height="44" rx="12" fill="{col}"/><text x="{fx+w/2}" y="{fy+7}" {B(800)} font-size="18" text-anchor="middle" fill="{K}">{f}</text>')
        if k<len(flow)-1:
            ax=fx+w+spare/2
            s.append(f'<path d="M{ax-8},{fy-8} l9,8 l-9,8" fill="none" stroke="{E}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
        fx+=w+spare
s.append(f'<rect y="{H-60}" width="{W}" height="60" fill="{E}"/>')
s.append(f'<text x="80" y="{H-22}" {B(700)} font-size="20" fill="{C}">Full guides: gimonschtur.github.io/tigutiguay_toolkit</text>')
s.append(f'<text x="{W-80}" y="{H-22}" {D} font-size="22" text-anchor="end" fill="{G}">Tigu-Tiguay</text>')
s.append('</svg>')
import tempfile
svg_path = Path(tempfile.mkdtemp()) / 'toolkit-at-a-glance.svg'
svg_path.write_text('\n'.join(s))
subprocess.run(['rsvg-convert', '-w', '1600', str(svg_path), '-o', str(ROOT / 'docs' / 'assets' / 'toolkit-at-a-glance.png')], check=True)
print('Drew the infographic')
