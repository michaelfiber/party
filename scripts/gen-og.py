#!/usr/bin/env python3
"""Generate the 1200x630 social share image static/og.png (needs chromium on PATH).

Run from anywhere: ./scripts/gen-og.py
"""
import os, random, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = shutil.which("chromium") or shutil.which("chromium-browser") or shutil.which("google-chrome")
if not CHROME:
    sys.exit("chromium not found")

def qr(n=21, cell=10):
    """A QR-looking pattern (finder squares plus seeded noise). Decorative, not scannable."""
    rnd = random.Random(7)
    out = ""
    def finder(x, y):
        return (f'<rect x="{x*cell}" y="{y*cell}" width="{7*cell}" height="{7*cell}" fill="#2b1055"/>'
                f'<rect x="{(x+1)*cell}" y="{(y+1)*cell}" width="{5*cell}" height="{5*cell}" fill="#fff"/>'
                f'<rect x="{(x+2)*cell}" y="{(y+2)*cell}" width="{3*cell}" height="{3*cell}" fill="#2b1055"/>')
    corners = [(0, 0), (n - 7, 0), (0, n - 7)]
    for y in range(n):
        for x in range(n):
            if any(cx - 1 <= x <= cx + 7 and cy - 1 <= y <= cy + 7 for cx, cy in corners):
                continue
            if rnd.random() < .5:
                out += f'<rect x="{x*cell}" y="{y*cell}" width="{cell}" height="{cell}" fill="#2b1055"/>'
    for cx, cy in corners:
        out += finder(cx, cy)
    return f'<svg width="{n*cell}" height="{n*cell}" viewBox="0 0 {n*cell} {n*cell}" shape-rendering="crispEdges">{out}</svg>'

def polaroid(c1, c2, face, rot, left, top, w=170):
    h = int(w * 1.2)
    return (f'<div class="pol" style="left:{left}px;top:{top}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)">'
            f'<svg viewBox="0 0 100 100" width="100%" style="display:block;border-radius:4px;background:linear-gradient(135deg,{c1},{c2})">{face}</svg></div>')

SMILE = ('<circle cx="50" cy="52" r="24" fill="#ffd9a8" stroke="#2b1055" stroke-width="3"/>'
         '<circle cx="42" cy="48" r="3" fill="#2b1055"/><circle cx="58" cy="48" r="3" fill="#2b1055"/>'
         '<path d="M40 58 Q50 69 60 58" fill="none" stroke="#2b1055" stroke-width="3" stroke-linecap="round"/>')
HAT = '<path d="M38 32 L50 6 L62 32Z" fill="#ffd23f" stroke="#2b1055" stroke-width="3" stroke-linejoin="round"/>'
PAGE = f"""<!doctype html><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,700&family=Source+Sans+3:wght@500;700&display=swap" rel="stylesheet">
<style>
*{{margin:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;position:relative;font-family:"Source Sans 3","Nimbus Sans",sans-serif;color:#fff;
background:linear-gradient(120deg,#7b2ff7 0%,#f50ca8 55%,#ff8a3d 100%)}}
.eyebrow{{position:absolute;left:72px;top:70px;font-size:22px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#ffd23f}}
h1{{position:absolute;left:72px;top:118px;font-family:"Fraunces",Georgia,serif;font-weight:700;font-size:150px;line-height:1;letter-spacing:-.03em;
text-shadow:6px 6px 0 #7b2ff7,12px 12px 0 rgba(43,16,85,.25)}}
p{{position:absolute;left:72px;top:318px;width:600px;font-size:36px;line-height:1.3;font-weight:500}}
.url{{position:absolute;left:72px;bottom:50px;font-size:30px;font-weight:700;color:#2b1055;background:#ffd23f;padding:8px 26px;border-radius:40px}}
.card{{position:absolute;left:760px;top:40px;width:260px;padding:20px;border-radius:22px;background:#fff;transform:rotate(-6deg);
box-shadow:0 22px 40px rgba(43,16,85,.45);text-align:center;color:#2b1055}}
.card b{{display:block;font-family:"Fraunces",serif;font-size:28px;margin-top:12px}}
.card span{{font-size:20px;color:#5d4a80}}
.card svg{{display:block;margin:0 auto}}
.pol{{position:absolute;background:#fff;padding:10px 10px 36px;border-radius:6px;box-shadow:0 16px 30px rgba(43,16,85,.4)}}
</style>
<div class="eyebrow">Disposable cameras, without the plastic</div>
<h1>Party Cam</h1>
<p>A QR code on every table. Guests snap photos and every shot lands in one shared album.</p>
<div class="url">party.pictures</div>
<div class="card">{qr(21, 10)}<b>Scan to snap a photo</b><span>Every shot goes in the album</span></div>
{polaroid('#3ecfff','#7dff6b',SMILE+HAT,7,1040,60,130)}
{polaroid('#ffd23f','#ff8a3d',SMILE,-5,1040,330,140)}
{polaroid('#b44dff','#ff3d7f',SMILE+HAT,4,830,440,150)}
"""
with tempfile.TemporaryDirectory() as d:
    src = os.path.join(d, "og.html")
    open(src, "w").write(PAGE)
    subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", "--window-size=1200,630", "--virtual-time-budget=6000",
                    "--screenshot=" + os.path.join(ROOT, "static", "og.png"), "file://" + src],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print("wrote static/og.png")
