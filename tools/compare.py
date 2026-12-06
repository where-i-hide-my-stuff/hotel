import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from contrast import P,CH,cr
def table(p):
    rows=''.join(f'<tr><td>{l}</td><td>{cr(a,b):.2f}:1</td><td>{"Pass" if cr(a,b)>=t else "Fail"}</td></tr>' for l,a,b,t in CH(p))
    return f'<table><thead><tr><th>Check</th><th>Ratio</th><th>AA</th></tr></thead>{rows}</table>'
def sw(p,names):
    return '<ul class="sw">'+''.join(f'<li><i style="background:{p[k]}"></i><b>{r}</b><code>{p[k]}</code></li>' for k,r in names)+'</ul>'
names=[('bg','Background'),('surface','Surface'),('ink','Text'),('muted','Muted text'),('primary','Primary'),('cta','Button'),('accent','Accent')]
A,B,C=list(P.values())
html='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>SOLSTICE: three design directions</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Almarai:wght@400;700&family=Amiri:ital,wght@0,400;0,700;1,400&family=Cairo:wght@400;700;800&family=Readex+Pro:wght@400;600&family=Tajawal:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{--ink:#1E2A3A}*{box-sizing:border-box}body{margin:0;font-family:Almarai,system-ui,sans-serif;background:#fff;color:#1E2A3A;line-height:1.5}
header.top{padding:28px 24px 8px;max-width:1500px;margin:auto}h1{font:800 clamp(26px,4vw,40px)/1.1 Cairo,sans-serif;margin:0 0 6px}p.lead{margin:0;max-width:75ch;color:#3A4A5C}
.note{max-width:1500px;margin:12px auto 0;padding:0 24px;font-size:14px;color:#3A4A5C}
.grid{display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));max-width:1500px;margin:20px auto;padding:0 24px}
.dir{border:1px solid #0002;border-radius:16px;overflow:hidden;background:#fff;display:flex;flex-direction:column}
.dir>h2{margin:0;padding:14px 18px;font:700 18px Cairo,sans-serif;border-bottom:1px solid #0002}
.dir .meta{padding:14px 18px;font-size:14px}.dir .meta p{margin:6px 0}
.mock{margin:0 18px;border-radius:12px;overflow:hidden;border:1px solid #0002}
.mock header{display:flex;align-items:center;gap:10px;padding:10px 14px;font-size:13px}
.mock header .logo{width:24px;height:24px;border-radius:50%}.mock header nav{margin-inline-start:auto;display:flex;gap:12px;align-items:center}
.theme{min-height:32px;padding:4px 10px;border-radius:999px;border:1.5px solid currentColor;background:transparent;color:inherit;font:600 12px inherit;display:inline-flex;gap:6px;align-items:center}
.btn{display:inline-block;padding:11px 18px;border-radius:10px;font-weight:700;font-size:14px;border:0}
.sw{list-style:none;padding:0;margin:8px 0;display:grid;grid-template-columns:1fr 1fr;gap:6px 12px}.sw li{display:flex;align-items:center;gap:6px;font-size:13px}.sw i{width:22px;height:22px;border-radius:6px;border:1px solid #0003;flex:none}.sw code{margin-inline-start:auto;font-size:12px}
table{border-collapse:collapse;width:100%;font-size:12.5px;margin:6px 0}td,th{border-bottom:1px solid #0002;padding:3px 4px;text-align:start}
.spec{font-size:13px;color:#3A4A5C}
.diff{max-width:1500px;margin:8px auto 40px;padding:0 24px}.diff table{font-size:14px}.diff td,.diff th{padding:8px;vertical-align:top}
.rec{background:#FFF3D6;border:1px solid #E3B24C;border-radius:12px;padding:14px 18px;margin:16px 0}
/* A */
.A{background:#FBF3E4;color:#1E2A3A;font-family:Almarai,sans-serif}.A h3{font:800 30px/1.05 Cairo,sans-serif;margin:0 0 8px}
.A .hero{position:relative;padding:26px 18px 0;text-align:center;overflow:hidden;background:linear-gradient(#FBF3E4,#FFE9C7)}
.A .arc{position:absolute;inset-inline:-10%;top:-130px;height:300px;border-radius:50%;border:3px dashed #FFB43B;opacity:.7}
.A .sunp{position:absolute;top:-4px;inset-inline-start:calc(50% - 150px);width:26px;height:26px;border-radius:50%;background:#FFB43B;box-shadow:0 0 0 8px #FFB43B44}
.A .bar{position:relative;margin:18px auto 20px;background:#fff;border-radius:14px;padding:10px;display:flex;gap:8px;box-shadow:0 8px 24px #1E2A3A22;text-align:start;font-size:12px;max-width:340px;z-index:2}
.A .bar span{flex:1;padding:4px 8px;border-inline-end:1px solid #0002}.A .bar span:last-of-type{border:0}.A .pic{display:block;width:100%;height:auto;margin-top:0}
/* B */
.B{background:#F7EEDF;color:#2B2118;font-family:Tajawal,sans-serif}.B h3{font:700 32px/1.1 Amiri,serif;margin:0 0 8px}
.B .hero{display:grid;grid-template-columns:1.1fr .9fr;gap:14px;padding:22px 16px}.B .arch{border-radius:999px 999px 14px 14px;overflow:hidden;border:3px solid #A04526;aspect-ratio:4/5}.B .arch img{width:100%;height:100%;object-fit:cover;display:block}
.B .eyebrow{font-size:12px;color:#5C4B3C;border-bottom:2px solid #8DB255;display:inline-block;margin-bottom:8px}
.B .strip{display:flex;gap:8px;padding:0 16px 16px}.B .strip div{flex:1;background:#FFFAF1;border-radius:60px 60px 8px 8px;padding:20px 8px 8px;font-size:12px;text-align:center;border:1px solid #A0452633}
/* C */
.C{background:#F1FAF9;color:#0F2A3A;font-family:'Readex Pro',sans-serif}.C h3{font:600 28px/1.1 'Readex Pro',sans-serif;margin:0 0 8px}
.C .hero{padding:20px 16px 0}.C .sbar{background:#fff;border:2px solid #0B6E99;border-radius:12px;padding:12px;display:grid;grid-template-columns:1fr 1fr;gap:8px;font-size:12px}
.C .sbar b{display:block;font-size:11px;color:#3F5B6B}.C .rooms{display:grid;gap:8px;padding:14px 16px}.C .row{display:flex;gap:10px;align-items:center;background:#fff;border-radius:10px;padding:8px;border:1px solid #0B6E9933;font-size:12px}
.C .row img{width:64px;height:44px;object-fit:cover;border-radius:6px}.C .row .p{margin-inline-start:auto;font-weight:600}
.C .tide{height:26px;background:linear-gradient(#F1FAF9,#F1FAF9)}.C .steps{display:flex;gap:4px;padding:0 16px 14px;font-size:11px}.C .steps span{flex:1;padding:6px 4px;text-align:center;border-radius:6px;background:#0B6E9922}.C .steps .on{background:#0B6E99;color:#fff}
</style>
<header class="top"><h1>SOLSTICE: three design directions</h1><p class="lead">Each direction differs in layout, type and signature element, not only color. All mock-ups are light by default. The theme and colour button is shown in every header. Hotel name, prices and rooms are DEMO CONTENT.</p></header>
<p class="note">Fonts load from Google Fonts when this page is opened online. Contrast ratios below were computed by script (tools/contrast.py), not estimated.</p>
<div class="grid">

<section class="dir"><h2>A. Sunlit Arc (recommended)</h2>
<div class="mock A"><header><img class="logo" src="images/solstice-confirmation-thumb.svg" alt=""><b>Solstice</b><nav><span>Rooms</span><span>Stay</span><button class="theme" type="button">&#9680; Theme</button></nav></header>
<div class="hero"><div class="arc"></div><div class="sunp"></div><h3>Wake up where the sun takes its time</h3><p style="margin:0 0 6px;font-size:14px">Sea-view rooms, slow mornings, easy booking.</p><div class="bar"><span><b>Dates</b><br>Add dates</span><span><b>Guests</b><br>2</span><span style="flex:none"><i class="btn" style="background:#C23F26;color:#fff;font-style:normal;padding:8px 12px">Check rooms</i></span></div></div>
<img class="pic" src="images/solstice-hero-main.svg" alt="" style="margin-top:0;display:block"></div>
<div class="meta"><p class="spec"><b>North star:</b> a sun that travels the page and your booking.<br><b>Inspiration:</b> sunrise arcs, painted beach posters, sundial.<br><b>Type:</b> Cairo (headings, buttons) + Almarai (body). Both have Arabic and Latin.<br><b>First screen:</b> centered headline, booking bar above a full-width scene.<br><b>Signature:</b> the Solstice Arc: a dashed sun path that fills as the guest moves through the booking steps.</p>
'''+sw(A,names)+table(A)+'''</div></section>

<section class="dir"><h2>B. Terrace Editorial</h2>
<div class="mock B"><header><img class="logo" src="images/solstice-dest-olive-terrace.svg" alt="" style="object-fit:cover"><b style="font-family:Amiri,serif;font-size:18px">Solstice</b><nav><span>Rooms</span><span>Stay</span><button class="theme" type="button">&#9680; Theme</button></nav></header>
<div class="hero"><div><span class="eyebrow">A small hotel by the sea</span><h3>Rooms with a view, and time to enjoy it</h3><p style="font-size:14px;margin:0 0 12px">Terraces, olive trees and long breakfasts.</p><i class="btn" style="background:#A04526;color:#fff;font-style:normal">Request a stay</i></div><div class="arch"><img src="images/solstice-dest-lantern-harbor.svg" alt=""></div></div>
<div class="strip"><div>Sea view</div><div>Garden</div><div>Terrace suite</div></div></div>
<div class="meta"><p class="spec"><b>North star:</b> a terrace you want to sit on.<br><b>Inspiration:</b> arched windows, terracotta, editorial travel magazines.<br><b>Type:</b> Amiri (headings, has Latin and Arabic) + Tajawal (body and UI).<br><b>First screen:</b> asymmetric split, text left, tall arched image right, rooms as arches below.<br><b>Signature:</b> arch-shaped frames for every image and room card.</p>
'''+sw(B,names)+table(B)+'''</div></section>

<section class="dir"><h2>C. Tide Line</h2>
<div class="mock C"><header><img class="logo" src="images/solstice-moment-sailing.svg" alt="" style="object-fit:cover"><b>Solstice</b><nav><span>Rooms</span><span>Stay</span><button class="theme" type="button">&#9680; Theme</button></nav></header>
<div class="hero"><h3>Book your sea-view stay in a minute</h3><div class="sbar"><div><b>Check-in</b>Add date</div><div><b>Check-out</b>Add date</div><div><b>Guests</b>2 guests</div><div><i class="btn" style="background:#0B6E99;color:#fff;font-style:normal;padding:8px 12px">Check rooms</i></div></div></div>
<div class="rooms"><div class="row"><img src="images/solstice-room-sea-view.svg" alt="">Sea view room<span class="p">DEMO price</span></div><div class="row"><img src="images/solstice-room-garden.svg" alt="">Garden room<span class="p">DEMO price</span></div></div>
<div class="steps"><span class="on">1 Dates</span><span>2 Room</span><span>3 Details</span><span>4 Review</span></div></div>
<div class="meta"><p class="spec"><b>North star:</b> the fastest honest path to a request.<br><b>Inspiration:</b> clean booking tools, nautical charts.<br><b>Type:</b> Readex Pro (headings and body; built for Arabic legibility, has Latin).<br><b>First screen:</b> left-aligned headline over a full search card, rooms listed right under it.<br><b>Signature:</b> the tide line: a wave progress line that rises with each booking step.</p>
'''+sw(C,names)+table(C)+'''</div></section>
</div>

<div class="diff"><h2 style="font-family:Cairo,sans-serif">Difference test</h2>
<table><thead><tr><th></th><th>A Sunlit Arc</th><th>B Terrace Editorial</th><th>C Tide Line</th></tr></thead>
<tr><td>Layout</td><td>Centered hero, booking bar above a full-width scene</td><td>Asymmetric split, arch cards</td><td>Search-first, list of rooms</td></tr>
<tr><td>Type</td><td>Cairo + Almarai (sans)</td><td>Amiri + Tajawal (serif + sans)</td><td>Readex Pro (single sans)</td></tr>
<tr><td>Signature</td><td>Dashed sun arc as progress</td><td>Arched image frames</td><td>Wave tide line as progress</td></tr>
<tr><td>Feel</td><td>Sunny, playful</td><td>Warm, editorial</td><td>Fresh, efficient</td></tr></table>
<div class="rec"><b>My recommendation: A, Sunlit Arc.</b> It is the most distinctive, matches the drawn images and your "bright, creative, animated" brief, and still puts the booking bar on the first screen. Choose C if booking speed matters more than personality. Choose B if you want an editorial, more premium feel.</div>
<p class="spec">All three pass WCAG AA in the checks above. Dark and high contrast themes are built in Phase 4 and measured then. Arabic RTL is not shown here because you chose English first. Screenshots are taken in Chrome; Google Fonts may fall back to system fonts there.</p></div>
</html>'''
open(os.path.join(os.path.dirname(__file__),'..','docs','comparison.html'),'w').write(html)
