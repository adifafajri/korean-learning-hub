import html as H

ICONS = open('icons.svg').read()

CSS = """
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0e0e0e);--ink:light-dark(#111111,#f2f2f2);--soft:light-dark(#5c5c5c,#a8a8a8);--line:light-dark(#e2e2e2,#2a2a2a);--grey:light-dark(#f3f3f1,#181818);--acc:#e4002b;--acct:light-dark(#c8001f,#ff5a72);--accsoft:light-dark(#fde6ea,#3a0f17)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16.5px/1.6 Archivo,system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{line-height:1.08;margin:0;font-weight:800;font-stretch:112%}
h2{font-size:clamp(28px,3.6vw,42px);margin-bottom:12px}
h3{font-size:19px;line-height:1.3;font-weight:700;font-stretch:100%}
p{margin:0 0 14px;max-width:68ch}
a{color:inherit}
img,video{max-width:100%;height:auto;display:block}
video{width:100%;background:#000}
.band{padding-block:clamp(36px,5vw,72px);padding-inline:max(5vw,16px)}
.wrap{max-width:1240px;margin:0 auto}
.lede{font-size:18px;color:var(--soft)}
.ic{width:24px;height:24px;flex:none;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
button:focus-visible,a:focus-visible,.track:focus-visible{outline:3px solid var(--acct);outline-offset:3px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}

.site{border-bottom:1px solid var(--line);padding-inline:max(5vw,16px)}
.site .id{display:flex;flex-wrap:wrap;gap:12px 28px;align-items:center;justify-content:space-between;padding-block:16px 8px}
.site .uni{display:flex;align-items:center;gap:14px}
.site .logo{background:#fff;padding:4px 6px;border-radius:4px}
.site .logo img{height:48px;width:auto}
.site .uni b,.site .me b{display:block;font-weight:700;line-height:1.25}
.site .uni span,.site .me span{font-size:14px;color:var(--soft)}
.site .me{text-align:end}
.tabs{display:flex;gap:0 26px;overflow-x:auto;font-size:15.5px}
.tabs a{flex:none;display:flex;align-items:center;gap:7px;padding:12px 0 13px;text-decoration:none;color:var(--soft);border-bottom:3px solid transparent}
.tabs a:hover{color:var(--ink)}
.tabs a[aria-current=page]{color:var(--ink);font-weight:700;border-bottom-color:var(--acc)}
.tabs a .ic{color:var(--tc)}
.tabs .ic{width:18px;height:18px}
@media(max-width:560px){.site .me{text-align:start}}

.hero .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,var(--hr,2fr));gap:clamp(24px,4vw,56px);align-items:center}
.kicker{color:var(--acct);font-weight:700;margin-bottom:14px;display:flex;align-items:center;gap:8px}
.hero h1{font-size:clamp(38px,4.8vw,54px);margin-bottom:20px}
.facts{list-style:none;padding:0;margin:22px 0 0;border-top:2px solid var(--ink)}
.facts li{display:flex;gap:12px;align-items:center;padding:12px 0;border-bottom:1px solid var(--line);font-size:15.5px}
.facts .ic{color:var(--acct)}
.hero .cover{margin:0;background:light-dark(#c9d6ef,#1d2433);display:grid;place-items:center;padding:clamp(16px,3vw,32px)}
.hero .cover img{max-height:640px;width:auto}
.hero figure{margin:0}
.hero .shot img{border:1px solid var(--line);width:100%}
.hero figcaption,.cap{font-size:14px;color:var(--soft);margin-top:8px}
@media(max-width:860px){.hero .wrap{grid-template-columns:minmax(0,1fr)}.hero .cover img{max-height:520px}}

.track{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;background:#000;scrollbar-width:none}
.track::-webkit-scrollbar{display:none}
.track img{flex:0 0 100%;width:100%;aspect-ratio:16/9;object-fit:contain;scroll-snap-align:start}
.ctrl{display:flex;align-items:center;gap:8px;margin-top:12px}
.ctrl button{width:44px;height:44px;border:1.5px solid var(--ink);background:var(--bg);color:var(--ink);font:inherit;font-size:20px;cursor:pointer;display:grid;place-items:center}
.ctrl button:hover{background:var(--ink);color:var(--bg)}
.ctrl .count{font-size:14px;color:var(--soft);margin-left:6px;font-variant-numeric:tabular-nums}
.thumbs{display:flex;gap:6px;overflow-x:auto;margin-top:10px;padding-bottom:4px}
.thumbs button{flex:0 0 78px;padding:0;border:2px solid transparent;background:none;cursor:pointer;opacity:.55}
.thumbs button[aria-current=true]{border-color:var(--acct);opacity:1}
.thumbs img{aspect-ratio:16/9;width:100%}

.brief{background:var(--ink);color:var(--bg)}
.brief .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:clamp(20px,4vw,56px)}
.brief h2{display:flex;gap:12px;align-items:center}
.brief h2 .ic{width:32px;height:32px;color:var(--acct)}
.brief blockquote{margin:0 0 18px;font-size:clamp(18px,2vw,22px);line-height:1.5}
.brief small{display:block;font-size:14px;opacity:.7;max-width:70ch}
@media(max-width:760px){.brief .wrap{grid-template-columns:minmax(0,1fr)}}

.steps{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(24px,3vw,44px);margin-top:28px}
.steps figure{margin:0}
.steps img{border:1px solid var(--line);width:100%}
.steps figcaption{margin-top:14px;font-size:15.5px;color:var(--soft);display:grid;grid-template-columns:40px minmax(0,1fr);gap:0 12px}
.steps figcaption .ic{grid-row:span 2;width:40px;height:40px;padding:8px;background:var(--accsoft);color:var(--acct)}
.steps figcaption b{color:var(--ink);font-weight:700;display:block;margin-bottom:2px}
@media(max-width:760px){.steps{grid-template-columns:minmax(0,1fr)}}

#pros{background:var(--grey)}
.cols{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(24px,4vw,64px);margin-top:24px}
.cols h3{display:flex;align-items:center;gap:10px;font-size:22px;padding-bottom:12px;border-bottom:2px solid var(--ink)}
.cols h3 .ic{width:28px;height:28px}
.cols .con h3 .ic{color:var(--acct)}
.cols ul{list-style:none;margin:0;padding:0}
.cols li{display:grid;grid-template-columns:24px minmax(0,1fr);gap:0 14px;padding:16px 0;border-bottom:1px solid var(--line)}
.cols li .ic{margin-top:2px;color:var(--soft)}
.cols li b{font-weight:700;display:block}
@media(max-width:760px){.cols{grid-template-columns:minmax(0,1fr)}}

.lineup{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(12px,2vw,24px);margin-top:24px}
.lineup figure{margin:0}
.lineup .frame{aspect-ratio:1;background:var(--grey);display:grid;place-items:center;overflow:hidden}
.lineup .frame img{width:100%;height:100%;object-fit:contain}
.lineup figcaption{padding-top:10px;font-size:15px;display:flex;justify-content:space-between;gap:8px;border-top:2px solid var(--line);margin-top:10px}
.lineup .win figcaption{border-top-color:var(--acct)}
.lineup figcaption b{font-weight:700}
.lineup figcaption span{color:var(--soft)}
@media(max-width:860px){.lineup{grid-template-columns:repeat(2,minmax(0,1fr))}}
.matrix{margin-top:clamp(20px,3vw,36px);overflow-x:auto}
.matrix table{border-collapse:collapse;width:100%;min-width:620px;font-size:15px}
.matrix th,.matrix td{text-align:left;padding:13px 12px;border-bottom:1px solid var(--line);vertical-align:top}
.matrix thead th{border-bottom:2px solid var(--ink);font-weight:700;white-space:nowrap}
.matrix thead .ic{width:18px;height:18px;vertical-align:-3px;margin-right:6px;color:var(--acct)}
.matrix tbody th{font-weight:700}
.matrix tr.win th,.matrix tr.win td{background:var(--accsoft)}
.tool{display:grid;grid-template-columns:minmax(0,var(--ml,1.2fr)) minmax(0,1fr);gap:clamp(20px,4vw,52px);padding-block:clamp(28px,4vw,48px);border-top:1px solid var(--line);align-items:start}
.tool.tall{--ml:.6fr}
.tool.tall video{aspect-ratio:9/16;width:auto;max-height:620px;margin-inline:auto}
.tool .media > img{width:100%;background:var(--grey)}
.tool .media figure{margin:0}
.tool .media figure img{width:100%}
.tool .media figure img{border:1px solid var(--line)}
.tool h3{font-size:22px}
.tool dl{margin:16px 0 0;display:grid;grid-template-columns:24px 6.5em minmax(0,1fr);gap:12px 10px;font-size:15.5px}
.tool dl .ic{width:20px;height:20px;margin-top:2px;color:var(--soft)}
.tool dt{font-weight:700}
.tool dd{margin:0;color:var(--soft)}
.tool .verdict{margin-top:16px;padding-top:14px;border-top:2px solid var(--ink);font-weight:600}
.why{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:clamp(20px,4vw,56px);margin-top:12px;padding-top:clamp(28px,4vw,48px);border-top:2px solid var(--ink)}
.why h3{font-size:26px;display:flex;gap:10px;align-items:center}
.why h3 .ic{width:28px;height:28px;color:var(--acct)}
@media(max-width:860px){.tool,.why{grid-template-columns:minmax(0,1fr)}.tool.tall video{max-height:520px}}
@media(max-width:480px){.tool dl{grid-template-columns:24px minmax(0,1fr)}.tool dd{grid-column:2}}

#education{background:var(--grey)}
.grid3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(20px,3vw,40px);margin-top:24px}
.grid3 .ic{width:44px;height:44px;padding:9px;background:var(--ink);color:var(--bg);margin-bottom:14px}
.grid3 h3{margin-bottom:8px}
.grid3 p{font-size:16px;color:var(--soft)}
.grid3.limits .ic{background:var(--acct);color:#fff}
.sub{margin-top:clamp(32px,4vw,52px);font-size:24px;padding-bottom:10px;border-bottom:2px solid var(--ink)}
@media(max-width:860px){.grid3{grid-template-columns:minmax(0,1fr)}}

#reflection .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:clamp(20px,4vw,56px)}
#reflection h2 .ic{width:40px;height:40px;color:var(--acct);display:block;margin-bottom:14px}
@media(max-width:760px){#reflection .wrap{grid-template-columns:minmax(0,1fr)}}
footer{border-top:1px solid var(--line);padding:22px max(5vw,16px);font-size:14px;color:var(--soft)}
.viewer .cap{margin:8px 0 0;font-size:15px;color:var(--ink);min-height:1.5em;max-width:none}
"""

TABS = [('index.html', 'home', 'Home', 'home'), ('presentation.html', 'monitor', 'Presentation', 'red'), ('images.html', 'image', 'Images', 'orange'),
        ('video.html', 'play', 'Video', 'green'), ('chatbot.html', 'chat', 'Chatbot', 'blue')]

PAL = {'red': ('#e4002b', '#c8001f', '#ff5a72', '#fde6ea', '#3a0f17'),
       'orange': ('#f26a00', '#b84a00', '#ff9a4a', '#ffeedd', '#3a2210'),
       'green': ('#12a150', '#0a7a3a', '#45d084', '#e2f5e9', '#0f2e1c'),
       'blue': ('#1f6feb', '#1858c4', '#6aa5ff', '#e4eeff', '#0f1f3a'),
       'home': ('#111111', '#111111', '#f2f2f2', '#f3f3f1', '#181818')}
ACCENTS = {k: f':root{{--acc:{a};--acct:light-dark({t},{d});--accsoft:light-dark({s},{sd})}}' for k, (a, t, d, s, sd) in PAL.items()}
TABCOL = ''.join(f'.tabs a[href="{f}"]{{--tc:{PAL[c][0]}}}' for f, i, n, c in [
    ('presentation.html', 0, 0, 'red'), ('images.html', 0, 0, 'orange'), ('video.html', 0, 0, 'green'), ('chatbot.html', 0, 0, 'blue')])

VIEWER_JS = """<script>
{
  for (const v of document.querySelectorAll('.viewer')) {
    const deck = v.dataset.deck, n = +v.dataset.n, track = v.querySelector('.track');
    const count = v.querySelector('.count'), hero = v.hasAttribute('data-thumbs');
    const caps = (v.dataset.caps || '').split('|'), capEl = v.querySelector('.cap');
    track.innerHTML = Array.from({length: n}, (_, i) =>
      `<img src="img/${deck}-${i + 1}.jpg" alt="${caps[i] || deck + ' slide ' + (i + 1)}" width="1280" height="720"${hero && i === 0 ? ' fetchpriority="high"' : ' loading="lazy"'}>`).join('');
    const th = v.querySelector('.thumbs');
    if (th) th.innerHTML = Array.from({length: n}, (_, i) =>
      `<button type="button" aria-label="Go to slide ${i + 1}"><img src="img/${deck}-${i + 1}-t.jpg" alt="" width="320" height="180" loading="lazy"></button>`).join('');
    const cur = () => Math.round(track.scrollLeft / track.clientWidth);
    const go = i => { i = Math.max(0, Math.min(n - 1, i)); track.scrollTo({left: i * track.clientWidth}); };
    const show = () => {
      const i = cur(); count.textContent = `${i + 1} of ${n}`;
      if (capEl) capEl.textContent = caps[i] || '';
      if (th) th.querySelectorAll('button').forEach((b, k) => b.setAttribute('aria-current', k === i));
    };
    v.querySelector('.prev').addEventListener('click', () => go(cur() - 1));
    v.querySelector('.next').addEventListener('click', () => go(cur() + 1));
    track.addEventListener('keydown', e => {
      if (e.key === 'ArrowRight') { e.preventDefault(); go(cur() + 1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(cur() - 1); }
    });
    if (th) th.addEventListener('click', e => { const b = e.target.closest('button'); if (b) go([...th.children].indexOf(b)); });
    let t; track.addEventListener('scroll', () => { clearTimeout(t); t = setTimeout(show, 60); });
    show();
  }
}
</script>"""


def ic(name, cls='ic'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def viewer(deck, n, label, thumbs=False, caps=None):
    t = ' data-thumbs' if thumbs else ''
    if caps: t += ' data-caps="' + H.escape('|'.join(caps)) + '"'
    th = '<div class="thumbs"></div>' if thumbs else ''
    return (f'<div class="viewer" data-deck="{deck}" data-n="{n}"{t}>'
            f'<div class="track" tabindex="0" aria-label="{label} deck, use left and right arrow keys"></div>'
            '<div class="ctrl"><button type="button" class="prev" aria-label="Previous slide">‹</button>'
            '<button type="button" class="next" aria-label="Next slide">›</button><span class="count" aria-live="polite"></span></div>'
            f'<p class="cap"></p>{th}</div>')


def shot(src, alt, w=1600, h=908, cap=None, lazy=True, cls=''):
    l = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure class="{cls}"><img src="img/{src}" alt="{H.escape(alt)}" width="{w}" height="{h}"{l}>{c}</figure>'


def video(src, poster, w, h):
    return (f'<video controls preload="metadata" playsinline poster="img/{poster}" width="{w}" height="{h}">'
            f'<source src="vid/{src}" type="video/mp4"></video>')


def li(items):
    return ''.join(f'<li>{ic(i)}<div><b>{t}</b>{x}</div></li>' for i, t, x in items)


def head(p):
    o = []
    o.append(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p["title"]}</title>
<meta name="claude:search" content="{H.escape(p["search"])}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800&display=swap" rel="stylesheet">
<style>{CSS}{TABCOL}{ACCENTS[p['accent']]}</style>
</head>
<body>
{ICONS}
<header class="site">
  <div class="wrap id">
    <div class="uni"><span class="logo"><img src="img/cnu-logo.png" alt="Chonnam National University" width="404" height="125"></span><div><b>AI Applications for Education</b><span>Final project portfolio</span></div></div>
    <div class="me"><b>Sampurno Adifa Fajri</b><span>202630349</span></div>
  </div>
  <nav class="wrap tabs" aria-label="Portfolio">''')
    for f, i, name, _ in TABS:
        cur = ' aria-current="page"' if f == p['file'] else ''
        o.append(f'<a href="{f}"{cur}>{ic(i)}{name}</a>')
    o.append('</nav>\n</header>')

    return '\n'.join(o)


def build(p):
    o = [head(p)]
    hr = p.get('hero_ratio', '2fr')
    facts = ''.join(f'<li>{ic(i)}{t}</li>' for i, t in p['facts'])
    intro = ''.join(f'<p>{x}</p>' for x in p['intro'])
    o.append(f'''<section class="hero band" aria-labelledby="title" style="--hr:{hr}"><div class="wrap">
<div><p class="kicker">{ic(p["kicker_icon"])}{p["kicker"]}</p><h1 id="title">{p["h1"]}</h1>{intro}<ul class="facts">{facts}</ul></div>
{p["hero"]}
</div></section>''')

    b = p['brief']
    o.append(f'''<section class="brief band" aria-labelledby="brief-h"><div class="wrap">
<h2 id="brief-h">{ic("pen")}{b["title"]}</h2>
<div><blockquote>{b["quote"]}</blockquote><small>{b["note"]}</small></div>
</div></section>''')

    pr = p['process']
    figs = ''.join(f'<figure><img src="img/{s}" alt="{H.escape(a)}" width="1600" height="{h}" loading="lazy">'
                   f'<figcaption>{ic(i)}<b>Figure {n+1}. {t}</b>{x}</figcaption></figure>'
                   for n, (s, h, a, i, t, x) in enumerate(pr['figs']))
    o.append(f'''<section id="process" class="band" aria-labelledby="process-h"><div class="wrap">
<h2 id="process-h">How I made it</h2><p class="lede">{pr["lede"]}</p><div class="steps">{figs}</div>
</div></section>''')

    pc = p['pros']
    o.append(f'''<section id="pros" class="band" aria-labelledby="pros-h"><div class="wrap">
<h2 id="pros-h">Pros and cons of {p["tool"]}</h2><p class="lede">{pc["lede"]}</p>
<div class="cols"><div><h3>{ic("plus")}Pros</h3><ul>{li(pc["pros"])}</ul></div>
<div class="con"><h3>{ic("minus")}Cons</h3><ul>{li(pc["cons"])}</ul></div></div>
</div></section>''')

    c = p['compare']
    thead = '<th>Tool</th>' + ''.join(f'<th>{ic(i)}{t}</th>' for i, t in c['head'])
    rows = ''
    for k, r in enumerate(c['rows']):
        cls = ' class="win"' if k == 0 else ''
        cells = ''.join(f'<td>{x}</td>' if not isinstance(x, tuple) else f'<td colspan="{x[1]}">{x[0]}</td>' for x in r[1:])
        rows += f'<tr{cls}><th>{r[0]}</th>{cells}</tr>'
    tools = ''
    for t in c['tools']:
        dl = ''.join(f'{ic(i)}<dt>{lab}</dt><dd>{x}</dd>' for i, lab, x in t['rows'])
        cls = ' tall' if t.get('tall') else ''
        tools += (f'<div class="tool{cls}"><div class="media">{t["media"]}</div><div><h3>{t["name"]}</h3>'
                  f'<dl>{dl}</dl>{t.get("extra","")}<p class="verdict">{t["verdict"]}</p></div></div>')
    why = ''.join(f'<p>{x}</p>' for x in c['why'])
    o.append(f'''<section id="compare" class="band" aria-labelledby="compare-h"><div class="wrap">
<h2 id="compare-h">Comparison with other tools</h2>{"".join(f"<p>{x}</p>" for x in c["intro"])}
{c.get("lineup","")}
<div class="matrix"><table><thead><tr>{thead}</tr></thead><tbody>{rows}</tbody></table></div>
{tools}
<div class="why"><h3>{ic("star")}Why I chose {p["tool"]}</h3><div>{why}</div></div>
</div></section>''')

    e = p['edu']
    g = lambda items: ''.join(f'<div>{ic(i)}<h3>{t}</h3><p>{x}</p></div>' for i, t, x in items)
    o.append(f'''<section id="education" class="band" aria-labelledby="edu-h"><div class="wrap">
<h2 id="edu-h">{e["title"]}</h2><p class="lede">{e["lede"]}</p>
<div class="grid3">{g(e["uses"])}</div>
<h3 class="sub">Limits and challenges</h3>
<div class="grid3 limits">{g(e["limits"])}</div>
</div></section>''')

    refl = ''.join(f'<p>{x}</p>' for x in p['reflection'])
    o.append(f'''<section id="reflection" class="band" aria-labelledby="ref-h"><div class="wrap">
<h2 id="ref-h">{ic("pen")}What I learned</h2><div>{refl}</div>
</div></section>
<footer>Sampurno Adifa Fajri · 202630349 · Chonnam National University · AI Applications for Education · December 2026</footer>''')
    if 'class="viewer"' in ''.join(o):
        o.append(VIEWER_JS)
    o.append('</body>\n</html>\n')
    return '\n'.join(o)


HOME_CSS = """<style>
.intro .wrap{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(24px,4vw,64px);align-items:center}
.intro h1{font-size:clamp(40px,5.4vw,64px);margin-bottom:22px}
.intro .lede{font-size:19px}
.collage{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.collage a{display:block;aspect-ratio:16/9;overflow:hidden;background:var(--grey);border-bottom:6px solid var(--c)}
.collage img{width:100%;height:100%;object-fit:cover}
@media(max-width:860px){.intro .wrap{grid-template-columns:minmax(0,1fr)}}
.idea{background:var(--ink);color:var(--bg)}
.idea .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:clamp(20px,4vw,56px)}
.idea .three{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:8px}
.idea .three b{display:block;font-size:17px;margin-bottom:4px}
.idea .three p{opacity:.8;font-size:15.5px}
@media(max-width:860px){.idea .wrap,.idea .three{grid-template-columns:minmax(0,1fr)}}
.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(16px,2.5vw,32px);margin-top:28px}
.card{display:grid;grid-template-rows:auto 1fr;text-decoration:none;color:inherit;background:var(--s);border:1px solid var(--line)}
.card .pic{aspect-ratio:16/9;overflow:hidden;background:#000}
.card .pic img{width:100%;height:100%;object-fit:cover;transition:transform .3s}
.card:hover .pic img{transform:scale(1.03)}
.card .txt{padding:clamp(18px,2.4vw,28px);display:flex;flex-direction:column;gap:10px}
.card .top{display:flex;align-items:center;gap:12px}
.card .top .ic{width:44px;height:44px;padding:9px;background:var(--c);color:#fff}
.card h3{font-size:26px;font-stretch:112%;font-weight:800}
.card .ttool{font-weight:700;color:var(--t)}
.card p{margin:0;color:var(--soft);font-size:16px}
.card .go{margin-top:auto;padding-top:8px;font-weight:700;color:var(--t)}
.card:focus-visible{outline:3px solid var(--c);outline-offset:3px}
@media(max-width:760px){.cards{grid-template-columns:minmax(0,1fr)}}
.method ol{list-style:none;padding:0;margin:24px 0 0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px;counter-reset:s}
.method li{border-top:2px solid var(--ink);padding-top:14px}
.method li b{display:block;font-size:17px;margin-bottom:6px}
.method li p{color:var(--soft);font-size:15.5px}
@media(max-width:860px){.method ol{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:480px){.method ol{grid-template-columns:minmax(0,1fr)}}
</style>"""


def build_home(h):
    o = [head(h), HOME_CSS]
    col = ''.join(f'<a href="{c["file"]}" style="--c:{PAL[c["color"]][0]}" aria-label="{c["name"]}"><img src="img/{c["img"]}" alt="" width="1280" height="720"{" fetchpriority=\"high\"" if k == 0 else ""}></a>' for k, c in enumerate(h['cards']))
    intro = ''.join(f'<p class="lede">{x}</p>' for x in h['intro'])
    o.append(f'''<section class="intro band" aria-labelledby="title"><div class="wrap">
<div><p class="kicker">{ic("home")}Final project</p><h1 id="title">{h["h1"]}</h1>{intro}</div>
<div class="collage">{col}</div>
</div></section>''')
    three = ''.join(f'<div><b>{t}</b><p>{x}</p></div>' for t, x in h['idea']['points'])
    o.append(f'''<section class="idea band" aria-labelledby="idea-h"><div class="wrap">
<h2 id="idea-h">{h["idea"]["title"]}</h2><div><p>{h["idea"]["text"]}</p><div class="three">{three}</div></div>
</div></section>''')
    cards = ''
    for c in h['cards']:
        a, t, d, s, sd = PAL[c['color']]
        cards += (f'<a class="card" href="{c["file"]}" style="--c:{a};--t:light-dark({t},{d});--s:light-dark({s},{sd})">'
                  f'<div class="pic"><img src="img/{c["img"]}" alt="{H.escape(c["alt"])}" width="1280" height="720" loading="lazy"></div>'
                  f'<div class="txt"><div class="top">{ic(c["icon"])}<h3>{c["name"]}</h3></div>'
                  f'<span class="ttool">Main tool: {c["tool"]}</span><p>{c["text"]}</p><p>Compared with {c["others"]}.</p>'
                  f'<span class="go">Open the {c["name"].lower()} page</span></div></a>')
    o.append(f'''<section class="band" aria-labelledby="sec-h"><div class="wrap">
<h2 id="sec-h">The four parts</h2><p class="lede">{h["cards_lede"]}</p><div class="cards">{cards}</div>
</div></section>''')
    steps = ''.join(f'<li><b>{t}</b><p>{x}</p></li>' for t, x in h['method'])
    o.append(f'''<section class="method band" style="background:var(--grey)" aria-labelledby="m-h"><div class="wrap">
<h2 id="m-h">How I did each part</h2><ol>{steps}</ol>
</div></section>
<footer>Sampurno Adifa Fajri · 202630349 · Chonnam National University · AI Applications for Education · December 2026</footer>
</body>
</html>
''')
    return '\n'.join(o)


if __name__ == '__main__':
    from content import PAGES
    from content import HOME
    for p in [HOME] + PAGES:
        s = build_home(p) if p is HOME else build(p)
        assert '—' not in s and '–' not in s, p['file']
        open(p['file'], 'w').write(s)
        print('wrote', p['file'], len(s))
