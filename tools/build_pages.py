"""Builds the Unwanah platform and product pages from one template.
Run from the repo root:  python3 tools/build_pages.py
Shared styles: assets/site.css   Shared behaviour: assets/site.js
"""
import html, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOGO = re.search(r'<svg width="0" height="0".*?</svg>', (ROOT / 'index.html').read_text(), re.S).group(0)
E = html.escape

PAGES = [('platform.html', 'Platform'), ('uwem.html', 'Uwem'), ('ukeme.html', 'Ukeme'),
         ('obi.html', 'Obi'), ('eka.html', 'Eka'), ('sauti.html', 'Sauti')]

ICON = {
 'breath': '<path d="M3 8h11a3 3 0 1 0-3-3"/><path d="M3 12h15a3 3 0 1 1-3 3"/><path d="M3 16h8"/>',
 'grid': '<rect x="4" y="4" width="16" height="16" rx="5"/><circle cx="9" cy="9" r="1"/><circle cx="15" cy="9" r="1"/><circle cx="9" cy="15" r="1"/><circle cx="15" cy="15" r="1"/>',
 'chip': '<rect x="7" y="7" width="10" height="10" rx="2"/><path d="M10 3v4M14 3v4M10 17v4M14 17v4M3 10h4M3 14h4M17 10h4M17 14h4"/>',
 'phone': '<rect x="7" y="3" width="10" height="18" rx="3"/><path d="M11 18h2"/>',
 'heart': '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
 'wave': '<path d="M3 12h3l2-5 3 10 3-8 2 3h5"/>',
 'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6l1.4 1.4M17 17l1.4 1.4M5.6 18.4 7 17M17 7l1.4-1.4"/>',
 'moon': '<path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z"/>',
 'run': '<circle cx="14" cy="4.5" r="1.8"/><path d="M8 21l3-6 3 2v5M6 11l3-3 4 1 2 3 3 1"/>',
 'core': '<rect x="8" y="3" width="8" height="18" rx="4"/><path d="M8 9h8"/>',
 'twist': '<path d="M20 12a8 8 0 1 1-3-6.2"/><path d="M20 4v4h-4"/>',
 'magnet': '<path d="M6 4v8a6 6 0 0 0 12 0V4h-4v8a2 2 0 0 1-4 0V4z"/>',
 'ear': '<path d="M7 9a5 5 0 0 1 10 0c0 3-3 4-3 7a3 3 0 0 1-6 0"/><path d="M10 9a2 2 0 0 1 4 0"/>',
 'screen': '<rect x="4" y="4" width="16" height="16" rx="6"/><path d="M8 13c1-2 2-2 3 0s2 2 3 0 2-2 2 0"/>',
 'share': '<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.2 11 15.8 7M8.2 13l7.6 4"/>',
 'strap': '<path d="M3 9h18v6H3z"/><rect x="9" y="8" width="6" height="8" rx="2"/>',
 'seed': '<path d="M12 3c5 3 6 9 0 18C6 12 7 6 12 3z"/><path d="M12 7v10"/>',
 'shield': '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/>',
 'base': '<rect x="3" y="14" width="18" height="5" rx="2.5"/><path d="M9 14V7a3 3 0 0 1 6 0v7"/>',
 'mask': '<path d="M4 9c0-2 3-3 8-3s8 1 8 3v3c0 4-4 7-8 7s-8-3-8-7z"/><rect x="9" y="11" width="6" height="5" rx="2"/>',
 'patch': '<rect x="8" y="8" width="8" height="8" rx="3"/><path d="M8 12H4a2 2 0 0 1 0-4M16 12h4a2 2 0 0 0 0-4"/>',
}

def icon(k):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg>'

# ---------- section builders ----------
def head(title, desc, url):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#000000">
<meta property="og:type" content="website">
<meta property="og:url" content="https://unwanah.com/{url}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="https://unwanah.com/og-image.png?v=7">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://unwanah.com/{url}">
<link rel="icon" type="image/svg+xml" href="assets/mark.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@300;400;500;600&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
'''

def navbar(cur):
    links = ''.join(f'<li><a href="{h}"{" class=cur" if h == cur else ""}>{"Sauti (clinical)" if n == "Sauti" else n}</a></li>' for h, n in PAGES)
    return f'''<nav id="nav">
  <div class="wrap nav-in">
    <a href="index.html" class="logo" aria-label="Unwanah home"><svg viewBox="10 44 437 112" role="img" aria-label="Unwanah"><use href="#wordmark"/></svg></a>
    <ul class="nav-links">{links}<li><a href="index.html#join" class="mob-only">Join the list</a></li></ul>
    <a href="index.html#join" class="btn btn-o nav-cta">Join the list</a>
    <button class="menu-btn" aria-label="Menu"><i></i><i></i></button>
  </div>
</nav>
{LOGO}
'''

def subnav(name, items):
    return '<div class="subnav"><div class="wrap"><b>' + E(name) + '</b>' + ''.join(f'<a href="#{i}">{E(t)}</a>' for i, t in items) + '</div></div>\n'

def hero(eyebrow, title, kind, lede, img, alt, status, actions):
    st = f'<span class="status {status[1]}">{E(status[0])}</span>' if status else ''
    acts = ''.join(f'<a href="{h}" class="btn {c}">{E(t)}</a>' for t, h, c in actions)
    return f'''<section class="p-hero" id="top">
  <div class="glow"></div>
  <div class="wrap p-hero-grid">
    <div>
      <div class="eyebrow reveal"><span class="dot"></span>{E(eyebrow)}</div>
      <h1 class="h-xl reveal d1">{title}</h1>
      <div class="kind reveal d1">{E(kind)}</div>
      <p class="lede reveal d2">{E(lede)}</p>
      <div class="p-actions reveal d3">{acts}{st}</div>
    </div>
    <div class="p-hero-img reveal d2"><img src="{img}" alt="{E(alt)}"></div>
  </div>
</section>
'''

def stats(items, light=False):
    cells = ''.join(f'<div class="reveal d{i % 4}"><b>{v}</b><span>{E(t)}</span></div>' for i, (v, t) in enumerate(items))
    return f'<section{" class=light data-nav=light" if light else ""} style="padding:{"80px" if light else "20px"} 0"><div class="wrap"><div class="stats">{cells}</div></div></section>\n'

def sec_open(id_, eyebrow, title, lede='', light=False, extra=''):
    l = ' light" data-nav="light' if light else ''
    ld = f'<p class="lede reveal d2" style="max-width:30em">{E(lede)}</p>' if lede else ''
    return f'''<section id="{id_}" class="sec{l}"{extra}>
  <div class="wrap">
    <div class="sec-head"><div><div class="eyebrow reveal">{E(eyebrow)}</div><h2 class="h-m reveal d1">{title}</h2></div>{ld}</div>
'''
SEC_CLOSE = '  </div>\n</section>\n'

def flow(steps, light=False, id_='how', eyebrow='How it works', title='', lede=''):
    n = len(steps)
    st = ''.join(f'<div class="fstep" style="--k:{k}"><div class="ico">{icon(ic)}</div><div><h4>{E(h)}</h4><p>{E(p)}</p></div></div>' for k, (ic, h, p) in enumerate(steps))
    return sec_open(id_, eyebrow, title, lede, light) + f'<div class="flow" style="--n:{n}"><i class="pulse"></i>{st}</div>\n' + SEC_CLOSE

def wave(kind, eyebrow, title, lede, legend, light=False, id_='signal'):
    lg = ''.join(f'<span><b style="background:{c}"></b>{E(t)}</span>' for c, t in legend)
    return sec_open(id_, eyebrow, title, lede, light) + f'''    <div class="wave-card reveal"><canvas data-wave="{kind}" aria-label="Sample animated signal"></canvas><div class="wave-legend">{lg}</div></div>
''' + SEC_CLOSE

def layers(id_, eyebrow, title, parts, gap=64):
    """parts: list of (plate_class, name, text). First item is the top of the stack."""
    n = len(parts)
    plates = ''.join(f'<div class="plate {c}" data-part="{k}" style="--i:{n - 1 - k}"><div class="f"></div></div>' for k, (c, _, _) in enumerate(parts))
    lis = ''.join(f'<li><b>{E(nm)}</b><span>{E(tx)}</span></li>' for _, nm, tx in parts)
    return f'''<section id="{id_}" class="layers" style="height:{120 + 60 * n}vh">
  <div class="layers-stage">
    <div class="wrap layers-grid">
      <div class="stack-wrap"><div class="stack" style="--gap:{min(gap, 470 // n)}px">{plates}</div></div>
      <div>
        <div class="eyebrow">{E(eyebrow)}</div>
        <h2 class="h-m sec-title" style="margin:16px 0 26px">{title}</h2>
        <ol class="parts">{lis}</ol>
        <p class="note">Simplified diagram of the design concept. Scroll to take it apart.</p>
      </div>
    </div>
  </div>
</section>
'''


def fits(core, line, pairs):
    """Opening band on each product page: which core it carries and what it pairs with."""
    cls = 'b' if core.startswith('Breath') else 'h'
    chips = ''.join(f'<a href="{u}">{E(t)}</a>' for t, u in pairs)
    return f'''<section class="fits"><div class="wrap fits-in reveal">
  <span class="cc-kind {cls}">{E(core)}</span>
  <p>{E(line)}</p>
  <div class="cc-rides"><span>Works with</span>{chips}<a href="index.html#together">One app, one base, one timeline</a></div>
</div></section>
'''

def seq(id_, src, n, head_title, caps, vh=480, crop=None, labels=None):
    # a caption may end with a list of part ids from labels.json to point at during that step
    cs = ''.join(f'<div class="seq-cap {c[0]}" data-from="{c[1]}" data-to="{c[2]}"'
                 + (f' data-parts="{",".join(c[6])}"' if len(c) > 6 else '')
                 + f'><div class="num">{c[3]}</div><h3>{E(c[4])}</h3><p>{E(c[5])}</p></div>'
                 for c in caps)
    hd = f'<div class="seq-head"><h2 class="h-m">{head_title}</h2></div>' if head_title else ''
    if crop:
        x, y, w, hh = crop
        cv = f'<canvas width="{w}" height="{hh}"></canvas>'
        lb = f' data-labels="{labels}"' if labels else ''
        return f'''<section id="{id_}" class="seq wide"{lb} data-src="{src}" data-n="{n}" data-crop="{x},{y},{w},{hh}" style="height:{vh}vh;--ar:{w}/{hh};--arn:{w / hh:.4f}">
  <div class="seq-stage">{hd}{cv}{cs}<div class="seq-bar"><i></i></div></div>
</section>
'''
    lb = f' data-labels="{labels}"' if labels else ''
    return f'''<section id="{id_}" class="seq"{lb} data-src="{src}" data-n="{n}" style="height:{vh}vh">
  <div class="seq-stage">{hd}<canvas width="860" height="1080"></canvas>{cs}<div class="seq-bar"><i></i></div></div>
</section>
'''

def split(id_, eyebrow, title, body, img, alt, ticks=(), rev=False, light=False, ar='1', extra=''):
    l = ' light" data-nav="light' if light else ''
    tk = ('<ul class="ticks">' + ''.join(f'<li class="reveal d{i % 3}">{E(t)}</li>' for i, t in enumerate(ticks)) + '</ul>') if ticks else ''
    bd = ''.join(f'<p class="lede reveal d2" style="margin-bottom:14px">{E(b)}</p>' for b in body)
    return f'''<section id="{id_}" class="sec{l}">
  <div class="wrap split{" rev" if rev else ""}">
    <div class="split-img" style="--ar:{ar}"><img src="{img}" alt="{E(alt)}" loading="lazy"></div>
    <div><div class="eyebrow reveal">{E(eyebrow)}</div><h2 class="h-m reveal d1">{title}</h2>{bd}{tk}{extra}</div>
  </div>
</section>
'''

def hotspots(id_, eyebrow, title, lede, img, alt, jsn, drop=(), ar='1', light=False, nudge=None):
    import json as _j
    pts = [q for q in _j.load(open(jsn))['points'] if q['id'] not in drop]
    for q in pts:
        if nudge and q['id'] in nudge:
            q['x'] += nudge[q['id']][0]; q['y'] += nudge[q['id']][1]
    l = ' light" data-nav="light' if light else ''
    # the number sits beside the device; a thin line runs from it to a small pin on the part
    for q in pts:
        q.setdefault('bx', q['x']); q.setdefault('by', q['y'])
    lines = ''.join(f'<line x1="{q['bx']*100:.2f}" y1="{q['by']*100:.2f}" x2="{q['x']*100:.2f}" y2="{q['y']*100:.2f}" data-i="{i}"/>' for i, q in enumerate(pts))
    pins = ''.join(f'<i class="hs-pin" style="left:{q['x']*100:.2f}%;top:{q['y']*100:.2f}%" data-i="{i}"></i>' for i, q in enumerate(pts))
    dots = f'<svg class="hs-lines" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">{lines}</svg>{pins}' + ''.join(f'<button class="hs-dot" style="left:{q['bx']*100:.2f}%;top:{q['by']*100:.2f}%" data-i="{i}" aria-label="{E(q['label'])}">{i + 1}</button>' for i, q in enumerate(pts))
    items = ''.join(f'<li data-i="{i}"><b>{i + 1}</b><span>{E(q['label'])}</span></li>' for i, q in enumerate(pts))
    return f'''<section id="{id_}" class="sec hs{l}">
  <div class="wrap">
    <div class="eyebrow reveal">{E(eyebrow)}</div><h2 class="h-l reveal d1">{title}</h2><p class="lede reveal d2">{E(lede)}</p>
    <div class="hs-grid">
      <figure class="hs-fig reveal" style="--ar:{ar}"><img src="{img}" alt="{E(alt)}" loading="lazy">{dots}</figure>
      <ol class="hs-list">{items}</ol>
    </div>
  </div>
</section>
'''

def cards(items, c=3):
    out = ''
    for i, it in enumerate(items):
        k, h, p = it[:3]
        img = f'<img src="{it[3]}" alt="{E(it[4])}" loading="lazy">' if len(it) > 4 and it[3] else ''
        href = it[5] if len(it) > 5 else None
        go = f'<span class="go">{E(it[6])} →</span>' if len(it) > 6 else ''
        tag = 'a' if href else 'div'
        hr = f' href="{href}"' if href else ''
        out += f'<{tag} class="card reveal d{i % 3}"{hr}>{img}<div class="k">{E(k)}</div><h3>{E(h)}</h3><p>{E(p)}</p>{go}</{tag}>'
    return f'<div class="cards" style="--c:{c}">{out}</div>\n'

def day(items):
    out = ''.join(f'<div class="moment reveal d{i % 4}"><small>{E(s)}</small><h4>{E(h)}</h4><p>{E(p)}</p></div>' for i, (s, h, p) in enumerate(items))
    return f'<div class="day" style="--n:{len(items)}">{out}</div>\n'

def app(id_, title, lede, screens):
    """screens: list of (file, tab, caption)"""
    ims = ''.join(f'<img src="assets/app/{f}.jpg" alt="Unwanah app screen: {E(c)}" loading="lazy">' for f, _, c in screens)
    tabs = ''.join(f'<button>{E(t)}</button>' for _, t, _ in screens)
    caps = ''.join(f'<p class="lede" data-cap style="margin-top:22px;font-size:17px">{E(c)}</p>' for _, _, c in screens)
    return f'''<section id="{id_}" class="sec light" data-nav="light">
  <div class="wrap app-split">
    <div class="phone reveal"><div class="screen">{ims}</div></div>
    <div><div class="eyebrow reveal">The Unwanah app</div><h2 class="h-m reveal d1" style="margin:18px 0 20px;max-width:13em">{title}</h2><p class="lede reveal d2">{E(lede)}</p>
      <div class="app-tabs reveal d2">{tabs}</div>{caps}<p class="note">App screens show sample data.</p></div>
  </div>
</section>
'''

def specs(rows, note='Design targets for the concept. Final specifications may change.', light=False):
    out = ''.join(f'<div class="reveal"><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a, b in rows)
    return sec_open('specs', 'Details', 'Design details.', '', light) + f'<dl class="specs">{out}</dl><p class="note">{E(note)}</p>\n' + SEC_CLOSE

def faq(qs, light=False):
    out = ''.join(f'<details class="reveal"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in qs)
    return sec_open('faq', 'Questions', 'Good questions.', '', light) + f'<div class="faq">{out}</div>\n' + SEC_CLOSE

FAMILY = {
 'uwem.html': ('Breath handheld', 'Unwanah Uwem', 'One morning breath, a calm read on your fuel for the day.', 'assets/handheld-hero.jpg', 'Unwanah Uwem breath handheld'),
 'ukeme.html': ('Training mask', 'Unwanah Ukeme', 'The same core, worn while you train.', 'assets/p/ukeme-hero.jpg', 'Unwanah Ukeme training mask'),
 'obi.html': ('Heart pod', 'Unwanah Obi', 'A slim pod that follows your heart and breathing overnight.', 'assets/p/obi-hero.jpg', 'Unwanah Obi heart pod'),
 'eka.html': ('Pregnancy belt', 'Unwanah Eka', 'A gentle belt that carries Obi through pregnancy.', 'assets/p/eka-belt.jpg', 'Unwanah Eka pregnancy belt concept'),
 'sauti.html': ('Clinical stethoscope', 'Unwanah Sauti', 'For clinicians. Hear and see sounds below human hearing.', 'assets/p/sauti-hero.jpg', 'Unwanah Sauti stethoscope chestpiece'),
}

def next_products(cur, light=False):
    items = [(k, h, p, img, alt, href, 'Explore') for href, (k, h, p, img, alt) in FAMILY.items() if href != cur]
    return sec_open('family', 'The family', 'More from Unwanah.', '', light) + cards(items, 4) + SEC_CLOSE

def cta(title, lede, actions):
    acts = ''.join(f'<a href="{h}" class="btn {c}">{E(t)}</a>' for t, h, c in actions)
    return f'''<section class="cta"><div class="wrap"><div class="eyebrow reveal">Unwanah</div><h2 class="h-l reveal d1">{title}</h2><p class="lede reveal d2">{E(lede)}</p><div class="p-actions reveal d3">{acts}</div></div></section>
'''

FOOT = '''<footer>
  <div class="wrap">
    <div class="foot">
      <a href="index.html" class="logo" style="color:#F2F0EC" aria-label="Unwanah home"><svg viewBox="10 44 437 112" aria-hidden="true"><use href="#wordmark"/></svg></a>
      <div class="foot-links"><a href="platform.html">Platform</a><a href="uwem.html">Uwem</a><a href="ukeme.html">Ukeme</a><a href="obi.html">Obi</a><a href="eka.html">Eka</a><a href="sauti.html">Sauti</a><a href="/privacy.html">Privacy</a><a href="/terms.html">Terms</a><span>A Umanah Systems Group company</span></div>
    </div>
    <p class="disclaimer">Unwanah wellness products are designed for general wellness and lifestyle use. They are not medical devices and are not intended to diagnose, treat, cure or prevent any disease. Unwanah Clinical products are in development, have not been cleared by the FDA and are not available for sale. Product images are design concepts and may change. Charts, signals and app screens show illustrative sample data. © 2026 Unwanah.</p>
  </div>
  <div class="mega" aria-hidden="true">UNWANAH</div>
</footer>
<script src="assets/site.js"></script>
</body>
</html>
'''

JOIN = ('Join the list', 'index.html#join', 'btn-o')

# ================= PAGES =================
def page_uwem():
    h = head('Unwanah Uwem · Breath handheld', 'Unwanah Uwem reads one slow breath and shows, in plain words, how your body is using fuel today.', 'uwem.html') + navbar('uwem.html')
    h += hero('Unwanah Uwem · Breath', 'Breathe out.<br>Know yourself.', 'The breath handheld',
              'Uwem means life in Ibibio. One slow breath each morning, and Uwem tells you in plain words how your body is using fuel today. It lives on your nightstand, not on your wrist.',
              'assets/handheld-hero.jpg', 'Unwanah Uwem breath handheld standing on its charging base with a green light',
              ('First release', 'first'), [JOIN, ('See how it works', '#how', 'btn-g')])
    h += subnav('Unwanah Uwem', [('how', 'How it works'), ('close', 'Up close'), ('apart', 'Apart'), ('cutaway', 'See inside'), ('core', 'The core'), ('lights', 'Lights'), ('base', 'Base'), ('day', 'Your day'), ('app', 'App'), ('specs', 'Details'), ('faq', 'FAQ')])
    h += fits('Breath core', 'Uwem carries the breath core at home. Lift the core out and it rides in Ukeme when you train. Wear Obi overnight and your night and morning breath land side by side.', [('Ukeme', 'ukeme.html'), ('Obi', 'obi.html')])
    h += stats([('<em>1</em> breath', 'is all a reading takes'), ('<em>64</em>', 'tiny sensors read every breath'), ('<em>3</em> parts', 'mouthpiece, core and handle'), ('<em>0</em>', 'buzzing notifications during the day')])
    h += flow([('breath', 'Breathe in slowly', 'Sit down, relax, and take one calm breath in through your nose.'),
               ('core', 'Breathe out into Uwem', 'The light guides your pace. Uwem waits for the air from deep in your lungs.'),
               ('grid', '64 sensors read it', 'Each sensor reacts a little differently to the natural compounds in your breath, making a pattern.'),
               ('phone', 'One clear read', 'The app turns that pattern into one sentence and one next step for your day.')],
              title='One breath. About a minute.', lede='No needles, no straps, no waiting for a lab. Uwem is built around a single calm breath.')
    h += wave('breath', 'What Uwem listens for', 'It waits for the deep part of your breath.',
              'The first air you breathe out sits in your mouth and throat. Uwem watches the shape of your breath and reads the part that comes from deep in your lungs, shown in green.',
              [('#3DDC97', 'Your breath out'), ('rgba(61,220,151,.4)', 'The part Uwem reads')])
    h += seq('close', 'assets/spin/f_###.jpg', 96, '', [
        ('l', 0.02, 0.2, '01', 'Shaped after the kola nut.', 'Four soft sides at the base round into an oval as it rises. It sits in the hand like a river stone.'),
        ('r', 0.22, 0.41, '02', 'One flush button, shaped like our logo.', 'Its two halves light up in orange and green, so you can see at a glance that Uwem is on.'),
        ('l', 0.43, 0.62, '03', 'A cover that clicks on.', 'The magnetic cover protects the mouthpiece in your bag. Lift it off and the mouthpiece is ready.'),
        ('r', 0.66, 1.01, '04', 'Charges on its kola base.', 'Four gold contacts underneath meet spring pins in the base, and magnets centre it as you set it down.')], vh=520)
    h += seq('explode', 'assets/uwem/explode/f_###.jpg', 48, 'Three parts. No tools.', [
        ('c', 0.0, 0.2, '01', 'Twist to unlock', 'A short twist of the mouthpiece lines up the dots and frees it.', ['cover', 'mouth']),
        ('c', 0.2, 0.62, '02', 'It opens up', 'Cover, mouthpiece, core and handle separate along one line.', ['cover', 'mouth', 'core', 'handle', 'cradle']),
        ('c', 0.62, 1.01, '03', 'And clicks back together', 'Magnets and a quarter-turn lock bring it back into one calm object.', ['mouth', 'core', 'handle'])],
        vh=460, crop=(230, 140, 400, 900), labels='assets/uwem/explode/labels.json')
    h += hotspots('apart', 'Take it apart', 'Twist, lift, twist.', 'Uwem comes apart by hand, without tools. The mouthpiece twists and lifts off, and the core unlocks from the handle with a quarter turn.', 'assets/p/uwem-exploded.jpg', 'Unwanah Uwem taken apart above its charging base', 'tools/data/uwem-exploded.json', ar='1100/1438')
    h += seq('cutaway', 'assets/uwem/cutaway/f_###.jpg', 48, 'See inside.', [
        ('c', 0.0, 0.26, '01', 'Lift the cover', 'The magnetic cover comes off, and the mouthpiece is ready for your breath.', ['mouth', 'cradle']),
        ('c', 0.26, 0.68, '02', 'Look through the shell', 'Inside are the 64-sensor breath array, the board that reads it, and two batteries: a small one in the core and an extra one in the handle.', ['sensor', 'board', 'cell', 'hcell', 'hboard']),
        ('c', 0.68, 1.01, '03', 'Follow your breath', 'Breath flows in through the mouthpiece, across the sensors in the core and out again. The green lines show its path.', ['mouth', 'sensor'])],
        vh=440, crop=(180, 80, 500, 960), labels='assets/uwem/cutaway/labels.json')
    h += seq('core', 'assets/uwem/coreswap/f_###.jpg', 48, 'Buy once. Grow with it.', [
        ('c', 0.0, 0.23, '01', 'Lift the cover off', 'The magnetic cover lifts straight off.', ['cover', 'handle', 'cradle']),
        ('c', 0.23, 0.55, '02', 'Twist the mouthpiece, then lift it off', 'Magnets pull it on and a short twist locks it, so it cannot fall off. Twist until the dots line up, then lift it off to rinse it.', ['mouth', 'lock']),
        ('c', 0.55, 1.01, '03', 'Turn the core, then lift it out', 'A quarter turn unlocks it. Everything that reads your breath is inside the core, ready to slide into Unwanah Ukeme.', ['core', 'handle'])],
        vh=460, crop=(100, 40, 660, 1040), labels='assets/uwem/coreswap/labels.json')
    h += sec_open('lights', 'The button', 'One button. Three lights.', 'The button is the split kola from our logo. Its colours tell you how Uwem is doing, without a screen.') + cards([
        ('On', 'Orange and green, steady', 'Uwem is awake and ready for a breath.', 'assets/btn-on.jpg', 'Power button lit orange and green'),
        ('Charging', 'The green half pulses', 'Uwem is on its base and filling up.', 'assets/btn-charging.jpg', 'Power button with green half glowing'),
        ('Battery low', 'Both halves turn red', 'Time to set it back on its base.', 'assets/btn-low.jpg', 'Power button lit red')]) + SEC_CLOSE
    h += split('base', 'The base', 'A base that holds it upright.', ['The four-sided base cradles the handle and glows softly underneath. It plugs in with USB-C, and UNWANAH sits quietly on the front.', 'Every Unwanah device charges on the same base, so one base on your nightstand covers the whole family.'],
               'assets/cradle.jpg', 'Uwem standing in its charging base', ['Magnets centre it as you set it down', 'Four gold contacts, no cable to plug in each night', 'Soft green glow while charging'])
    h += split('under', 'Underneath', 'Four gold contacts.', ['Turn Uwem over and you find four gold contacts in a flush ring. They meet spring pins in the base, so charging is just setting it down.'],
               'assets/underside.jpg', 'Underside of Uwem with four gold charging contacts', rev=True)
    h += sec_open('day', 'Your day', 'Two calm moments a day.', 'Not a tracker that buzzes all day. A moment in the morning and one in the evening.', light=True) + day([
        ('Morning', 'Wake-up breath', 'See whether you woke up burning mostly fat or carbs, plus one simple next step.'),
        ('Before training', 'Check your fuel', 'A quick breath before a workout shows what your body has to work with.'),
        ('After a meal', 'See the shift', 'Watch how a meal moves your read over the next hour or two.'),
        ('Evening', 'Close the day', 'One last breath, and the app shows how your day went on a single dial.')]) + SEC_CLOSE
    h += app('app', 'Your breath, explained in a sentence.', 'Every reading becomes one plain sentence and one next step. No charts to decode unless you want them.', [
        ('01-today', 'Today', 'Wake up to one clear read on your fuel, plus one next move for the day.'),
        ('02-breathe', 'Breathe', 'The lungs light up as you breathe out, and Uwem waits for the deep-lung part.'),
        ('03-result', 'Result', 'Your breath print from all 64 sensors, compared with your usual morning.'),
        ('05-trends', 'Patterns', 'Unwanah spots what repeats and suggests one change to try.')])
    h += specs([('Shape', 'Four-sided kola base rounding into an oval'), ('Colours', 'Black first, white later'), ('Sensing', '64-sensor breath array in a removable core'),
                ('Parts', 'Magnetic mouthpiece and cover, quarter-turn core, handle'), ('Button', 'Flush logo button with orange, green and red states'),
                ('Charging', 'Four-sided base, magnets and gold contacts, USB-C'), ('Connection', 'Bluetooth to the Unwanah app'), ('Works with', 'Unwanah Ukeme (the same core)')])
    h += faq([('What does Uwem actually tell me?', 'It shows how your body is using fuel right now, from mostly fat to mostly carbs, in a plain sentence with one suggestion. It is a wellness read, not a medical test.'),
              ('Do I need to do anything before a reading?', 'Sit down, breathe normally for a moment, then take one slow breath out into Uwem. The light shows you the pace.'),
              ('How do I clean it?', 'Twist the mouthpiece a quarter turn and lift it off, rinse it, let it dry, then set it back on its magnets and twist to lock. The cover keeps it clean between readings.'),
              ('Can I share it with my family?', 'The plan is for each person to have their own profile in the app. Mouthpieces will be easy to swap.'),
              ('What is the core for?', 'The core holds everything that reads your breath. Twist it out of the handle and it slides into Unwanah Ukeme, so you can use the same sensors while you train.')])
    h += next_products('uwem.html')
    h += cta('Be first to breathe with Uwem.', 'Join the early list and we will tell you when Unwanah Uwem is ready.', [JOIN, ('Explore the platform', 'platform.html', 'btn-g')])
    return h + FOOT

def page_ukeme():
    h = head('Unwanah Ukeme · Training mask', 'Unwanah Ukeme is a light training mask that carries the Uwem core, following every breath of your workout.', 'ukeme.html') + navbar('ukeme.html')
    h += hero('Unwanah Ukeme · Training', 'Every breath<br>of your workout.', 'The training mask',
              'Ukeme means ability in Ibibio. Slide the core from Uwem into this light sport mask, and it follows every breath in and out while you run, ride or lift.',
              'assets/p/ukeme-hero.jpg', 'Unwanah Ukeme training mask in black with a green light on the side pod',
              ('In development', ''), [JOIN, ('See how it works', '#how', 'btn-g')])
    h += subnav('Unwanah Ukeme', [('how', 'How it works'), ('signal', 'While you train'), ('explode', 'Apart'), ('apart', 'Parts'), ('cutaway', 'See inside'), ('core', 'The core'), ('fit', 'Fit'), ('colours', 'Colours'), ('session', 'A session'), ('app', 'App'), ('specs', 'Details'), ('faq', 'FAQ')])
    h += fits('Breath core', 'Ukeme carries the same breath core as Uwem. Wear Obi on your chest too, and breath, effort and heart show up together, live.', [('Uwem', 'uwem.html'), ('Obi', 'obi.html')])
    h += stats([('<em>1</em> core', 'shared with Uwem'), ('<em>2</em> sensors', 'for airflow and oxygen in the mask'), ('<em>Live</em>', 'every breath in and out, followed'), ('<em>0</em>', 'tubes or carts')])
    h += flow([('core', 'Slide the core in', 'Twist the core out of Uwem and slide it sideways into the mask pod. It clicks in.'),
               ('mask', 'Put it on', 'A soft seal sits over your nose and mouth. One strap goes around your head.'),
               ('run', 'Train as usual', 'Ukeme follows every breath in and out, along with how hard you are working.'),
               ('phone', 'See it live', 'Your phone shows your effort and fuel live, with a calm coach that helps you hold your pace.')],
              title='From nightstand to training in a twist.', lede='Ukeme has no sensing core of its own. It borrows the one from Uwem, so you buy the sensors once.')
    h += wave('train', 'While you train', 'Breath by breath, live.', 'Ukeme measures how much air moves with each breath, and the core reads what is in it. Together they show your effort and your fuel as you go.',
              [('#5BC8F5', 'Air in and out'), ('#FF7A2F', 'Effort')])
    h += seq('explode', 'assets/ukeme/explode/f_###.jpg', 48, 'Every part, in its place.', [
        ('c', 0.0, 0.2, '01', 'One mask, one pod', 'A soft seal and a knit shield over your nose and mouth, with the pod on the side.', ['seal', 'shield', 'pod']),
        ('c', 0.2, 0.62, '02', 'It opens up', 'The side door, the shared core, the airflow and oxygen sensors, and the grille cap come apart.', ['door', 'core', 'flow', 'o2', 'cap']),
        ('c', 0.62, 1.01, '03', 'And comes back together', 'Magnets hold the pod to the shield, and one latch holds the core inside.', ['pod', 'latch', 'shield'])],
        vh=440, crop=(80, 250, 740, 600), labels='assets/ukeme/explode/labels.json')
    h += hotspots('apart', 'Each part, named', 'What you just saw.', 'Point at a number to see what each part does.', 'assets/p/ukeme-exploded.jpg', 'Unwanah Ukeme taken apart, with the core and side pod pulled out', 'tools/data/ukeme-exploded.json', drop=('button', 'power'), ar='1600/1067', nudge={'o2': (0, -0.04), 'flow': (0, 0.03)})
    h += seq('cutaway', 'assets/ukeme/cutaway/f_###.jpg', 48, 'See inside.', [
        ('c', 0.0, 0.3, '01', 'The pod on the side', 'The core sits in a sealed pod beside your cheek, so your view stays clear.', ['seal', 'shield', 'pod']),
        ('c', 0.3, 0.62, '02', 'Look inside the pod', 'The same core from Uwem lies sideways in the pod, with the airflow and oxygen sensors around it.', ['core', 'flow', 'o2']),
        ('c', 0.62, 1.01, '03', 'Every breath, measured', 'Breath passes across the sensors and out through the honeycomb grille. The green lines show its path.', ['door', 'cap'])],
        vh=400, crop=(0, 90, 830, 670), labels='assets/ukeme/cutaway/labels.json')
    h += seq('core', 'assets/ukeme/corein/f_###.jpg', 48, 'Slide, click, train.', [
        ('c', 0.0, 0.45, '01', 'Slide the core in', 'The core from Uwem slides sideways into the pod.', ['core', 'pod', 'shield']),
        ('c', 0.45, 0.78, '02', 'Close the side door', 'The door carries the green light, the flush power button and the pins the core plugs into.', ['door']),
        ('c', 0.78, 1.01, '03', 'Slide the latch up', 'The latch locks the core in, sealed against sweat. Slide it down to take the core back to Uwem.', ['latch'])],
        vh=400, crop=(0, 210, 780, 680), labels='assets/ukeme/corein/labels.json')
    h += sec_open('fit', 'Fit', 'Light enough to forget.', 'It sits low over your nose and mouth, with the pod on the side so your view stays clear.') + \
        '<div class="gallery under" style="--c:3;--ar:900/1050">' + ''.join(f'<figure class="reveal d{i}"><img src="{s}" alt="{E(a)}" loading="lazy"><figcaption>{E(c)}</figcaption></figure>' for i, (s, a, c) in enumerate([
            ('assets/p/ukeme-worn-front.jpg', 'Ukeme on a head form, from the front', 'Front'), ('assets/p/ukeme-worn-tq.jpg', 'Ukeme on a head form, from three quarters', 'Three quarters'), ('assets/p/ukeme-worn-side.jpg', 'Ukeme on a head form, from the side, showing the pod', 'Side')])) + '</div>\n' + SEC_CLOSE
    h += split('colours', 'Colours', 'Black for training. White for the studio.', ['Ukeme starts in black, with a white version planned. The pod, light and core are the same in both.'],
               'assets/p/ukeme-white.jpg', 'Ukeme in white', rev=True, ar='4/3')
    h += sec_open('session', 'A session', 'What a workout looks like.', 'Ukeme is made for steady training, not for wearing all day.', light=True) + day([
        ('Warm-up', 'Find your baseline', 'The first minutes set your starting point for the day.'),
        ('Steady effort', 'Hold your pace', 'A calm coach nudges you when you drift above or below your target.'),
        ('Intervals', 'See the swings', 'Watch your breathing and fuel shift as you push and recover.'),
        ('Cool-down', 'One summary', 'A single screen shows how the session went and what to try next time.')]) + SEC_CLOSE
    h += app('app', 'Train with a calm coach.', 'Live effort, fuel and pace on one screen, then a short summary when you finish.', [
        ('07-mask-workout', 'Workout', 'Live heart rate, effort and fuel while you run, with a coach that helps you hold your pace.'),
        ('06-all-devices', 'All devices', 'Uwem, Ukeme and Obi all feed one Today screen, one line per device you own.')])
    h += specs([('Core', 'Shared with Unwanah Uwem (64-sensor breath array, chip, battery)'), ('In the mask', 'Airflow sensor and room-temperature oxygen sensor'),
                ('Shell', 'Knit-covered front shield, soft silicone face seal'), ('Pod', 'Magnetic housing, slide-down latch, honeycomb grille cap'),
                ('Controls', 'Flush power button with light, slide-down latch'), ('Colours', 'Black, white planned'), ('Charging', 'On the shared four-sided base'), ('Connection', 'Bluetooth to the Unwanah app')])
    h += faq([('Do I need Uwem to use Ukeme?', 'Yes. Ukeme uses the sensing core from Uwem, so you buy the sensors once and move them between devices.'),
              ('Does it make breathing harder?', 'Ukeme is designed to let air flow freely through the honeycomb grille. It is a measuring mask, not a breathing-resistance trainer.'),
              ('Can I wash it?', 'The grille cap and face seal come off to rinse. The core is sealed against sweat.'),
              ('What sports is it for?', 'Steady training like running, cycling, rowing and gym sessions.'),
              ('When is it coming?', 'Ukeme follows Uwem. Join the list and we will tell you when it is ready.')])
    h += next_products('ukeme.html')
    h += cta('Train with Ukeme.', 'Join the early list and we will tell you when Unwanah Ukeme is ready.', [JOIN, ('Meet Uwem', 'uwem.html', 'btn-g')])
    return h + FOOT

def page_obi():
    h = head('Unwanah Obi · Heart pod', 'Unwanah Obi is a slim pod you wear overnight to follow your heart and breathing while you sleep.', 'obi.html') + navbar('obi.html')
    h += hero('Unwanah Obi · Heart', 'Listen to<br>your night.', 'The heart pod',
              'Obi means heart in Igbo, and kola in Yoruba. A slim pod, about the size of a coin, that you wear overnight. It listens to your heart and breathing and shows you in the morning how rested you are.',
              'assets/p/obi-hero.jpg', 'Unwanah Obi heart pod on its four-lobed charging base with a green glow',
              ('In development', ''), [JOIN, ('See how it works', '#how', 'btn-g')])
    h += subnav('Unwanah Obi', [('how', 'How it works'), ('signal', 'What it hears'), ('explode', 'Inside'), ('wear', 'Ways to wear'), ('charge', 'Charging'), ('night', 'Your night'), ('app', 'App'), ('specs', 'Details'), ('faq', 'FAQ')])
    h += fits('Heart core', 'Obi carries the heart core. It hears your heartbeat and your breathing at the chest, pairs with Ukeme in training and with Uwem in the morning.', [('Uwem', 'uwem.html'), ('Ukeme', 'ukeme.html'), ('Eka', 'eka.html')])
    h += stats([('<em>~30</em> mm', 'across, about the size of a coin'), ('<em>~7</em> mm', 'thin'), ('<em>2-3</em> days', 'battery, target'), ('<em>0</em>', 'screens. It just listens')])
    h += flow([('patch', 'Click it in', 'Obi clicks into a clear skin patch, a soft chest band or Unwanah Eka.'),
               ('moon', 'Wear it to sleep', 'Light enough to forget. The display and light stay dark while you sleep.'),
               ('heart', 'It listens', 'A very sensitive microphone hears your heartbeat and the slow rise and fall of your breathing.'),
               ('sun', 'A calm morning read', 'The app shows how rested you are, in one simple line.')],
              title='Wear it tonight. Read it tomorrow.', lede='Obi is not a watch and not a ring. It sits on your chest, close to the heart.')
    h += wave('heart', 'What Obi hears', 'Your heartbeat, and the slow wave beneath it.',
              'Obi uses a microphone that hears very low sounds, including the slow swell of your breathing that sits below the range of human hearing.',
              [('#FF7A2F', 'Heartbeat'), ('#5BC8F5', 'Slow breathing wave')])
    h += seq('explode', 'assets/obi/explode/f_###.jpg', 48, 'Small outside. Layered inside.', [
        ('l', 0.04, 0.22, '01', 'Top shell and dark glass', 'A polished bezel and a dark glass face, the same family look as Unwanah Sauti.'),
        ('r', 0.22, 0.36, '02', 'Light ring and main board', 'The ring glows orange while listening and green when done, and stays dark at night. Under it, a low-power Bluetooth chip and a motion sensor.'),
        ('l', 0.36, 0.5, '03', 'Thin battery', 'Rechargeable, with a target of two to three nights between charges.'),
        ('r', 0.5, 0.66, '04', 'Microphone and sealed base', 'A microphone that hears very slow, quiet sounds from the chest, above a sealed base with the magnet ring and charging contacts.'),
        ('l', 0.7, 1.01, '05', 'One thin pod', 'Every layer stacks back into a pod about the size of a coin.')], vh=480)
    h += split('wear', 'Ways to wear', 'Patch, band or belt.', ['The same pod clicks into three holders. Pick whatever is most comfortable for you.'],
               'assets/p/obi-mounts.jpg', 'Obi on a clear patch, a chest band and a belt', ['A thin clear patch, worn on the chest', 'A soft chest band for nights or training', 'Unwanah Eka, a gentle belt for pregnancy'], ar='3/2')
    h += sec_open('worn', 'On the body', 'Close to the heart.', '') + '<div class="gallery" style="--c:3;--ar:4/5">' + ''.join(
        f'<figure class="reveal d{i}"><img src="{s}" alt="{E(a)}" loading="lazy"><figcaption>{E(c)}</figcaption></figure>' for i, (s, a, c) in enumerate([
            ('assets/p/obi-patch-worn.jpg', 'Obi on a clear patch on the chest', 'Patch'), ('assets/p/obi-band-worn.jpg', 'Obi on a chest band', 'Chest band'), ('assets/p/eka-belt.jpg', 'Obi in the Eka belt', 'Unwanah Eka')])) + '</div>\n' + SEC_CLOSE
    h += split('charge', 'Charging', 'Same base as Uwem.', ['Obi rests on the same four-lobed kola base as the rest of the family, with the same magnets and gold contacts.'],
               'assets/p/obi-under.jpg', 'Underside of Obi next to its base', rev=True)
    h += sec_open('night', 'Your night', 'What a night looks like.', 'Obi works quietly while you sleep and saves the story for the morning.', light=True) + day([
        ('Bedtime', 'Click and wear', 'Put Obi in its patch or band. The light fades out.'),
        ('Falling asleep', 'Settling', 'Watch your heart and breathing slow as you drift off.'),
        ('Through the night', 'Quiet listening', 'Obi follows your heart and breathing through the night.'),
        ('Morning', 'How rested you are', 'One simple line in the app, next to your Uwem breath.')]) + SEC_CLOSE
    h += app('app', 'Your night, in one line.', 'Obi shows your heart and breathing overnight as a simple rest score, next to your morning breath.', [
        ('08-heart-night', 'Night', 'Your heart and breathing overnight, shown simply as how rested you are.'),
        ('06-all-devices', 'All devices', 'Obi sits next to Uwem and Ukeme on one Today screen.')])
    h += specs([('Size', 'About 30 mm across and 7 mm thin (target)'), ('Display', 'A small display under the dark glass top, with a light ring around it'), ('Sensing', 'Low-frequency microphone and motion sensor'),
                ('Battery', 'Two to three nights per charge (target)'), ('Chip', 'Low-power Bluetooth'), ('Ways to wear', 'Clear patch, chest band, Unwanah Eka belt'), ('Charging', 'On the shared four-lobed base')])
    h += faq([('Is Obi a medical device?', 'No. Obi is a wellness device that shows patterns in your heart and breathing to help you understand your rest. It does not diagnose anything.'),
              ('Does it have a screen?', 'Yes. A small display under the glass top shows your heart wave and status at a glance. It stays dark while you sleep, and the full picture is in the app.'),
              ('How is it different from Unwanah Sauti?', 'Sauti is a clinical stethoscope for doctors. Obi is a small wellness pod you wear at home.'),
              ('Is the patch reusable?', 'The pod is. The clear patch is designed to be replaced, and the band and belt are washable.')])
    h += next_products('obi.html')
    h += cta('Sleep with Obi.', 'Join the early list and we will tell you when Unwanah Obi is ready.', [JOIN, ('Explore the platform', 'platform.html', 'btn-g')])
    return h + FOOT

def page_eka():
    h = head('Unwanah Eka · Pregnancy belt', 'Unwanah Eka is a gentle belt that carries the Obi heart pod for calm check-ins during pregnancy.', 'eka.html') + navbar('eka.html')
    h += hero('Unwanah Eka · Pregnancy', 'Calm, for<br>the two of you.', 'The pregnancy belt',
              'Eka means mother in Ibibio. A soft, adjustable belt that carries Unwanah Obi, for calm check-ins on your heart, breathing and rest as your body changes.',
              'assets/p/eka-belt.jpg', 'Unwanah Eka belt worn across a pregnant body form with the Obi pod at the front',
              ('Coming later', ''), [JOIN, ('See how it works', '#how', 'btn-g')])
    h += subnav('Unwanah Eka', [('how', 'How it works'), ('signal', 'What it shows'), ('inside', 'Inside'), ('fit', 'Fit'), ('moments', 'Moments'), ('care', 'Our promise'), ('faq', 'FAQ')])
    h += fits('Heart core', 'Eka carries the same heart core as Obi, in a gentle belt, on the same app and the same base as the rest of the family.', [('Obi', 'obi.html'), ('Uwem', 'uwem.html')])
    h += stats([('<em>1</em> pod', 'Unwanah Obi, clicked into the belt'), ('<em>Soft</em>', 'adjustable, washable band'), ('<em>0</em>', 'alarms or alerts'), ('<em>1</em> app', 'shared with your family')])
    h += flow([('heart', 'Click Obi in', 'The same Obi pod clicks into a dock on the front of the belt.'),
               ('strap', 'Wear it low and soft', 'The band sits gently under or across the bump and adjusts as you grow.'),
               ('wave', 'Rest and breathe', 'Obi listens to your heart and breathing while you rest.'),
               ('phone', 'A gentle summary', 'The app shows how your rest went, in calm words, with nothing alarming.')],
              title='Built on Obi.', lede='Eka has no electronics of its own. It is a comfortable way to wear Obi during pregnancy.')
    h += wave('eka', 'What it shows', 'Your heart, your breathing, your rest.', 'Eka is about calm moments, not alerts. You see gentle patterns over days and weeks, never a warning light.',
              [('#5BC8F5', 'Breathing'), ('#FF8FB1', 'Heart'), ('#3DDC97', 'Moments of movement')])
    h += layers('inside', 'Inside Eka', 'Soft on the outside. Obi on the inside.', [
        ('strap', 'Outer band', 'A soft, stretchy band with a gentle green edge you can see in a dim room.'),
        ('knit', 'Breathable lining', 'A smooth lining that sits against the skin.'),
        ('cap', 'Pod dock', 'Holds Obi in place with magnets, right where it can listen.'),
        ('glass', 'Unwanah Obi', 'The same heart pod you can wear on a patch or a chest band.'),
        ('ring', 'Light ring', 'A soft glow while listening that stays dark when you sleep.')], gap=70)
    h += split('fit', 'Fit', 'Grows with you.', ['One soft band adjusts from early pregnancy to the final weeks. It is designed to be easy to put on lying down or sitting up.'],
               'assets/p/obi-mounts.jpg', 'Obi shown on a patch, a band and a belt', ['Adjusts as your body changes', 'Washable band, removable pod', 'Light enough to wear while resting'], ar='3/2')
    h += sec_open('moments', 'Moments', 'Made for quiet moments.', 'Eka is for resting, not for wearing all day.', light=True) + day([
        ('Morning', 'A slow start', 'A few minutes lying down with Eka, then one calm line in the app.'),
        ('Afternoon', 'A pause', 'Put your feet up and see how your breathing settles.'),
        ('Evening', 'Wind down', 'A calm read before bed, alongside your Uwem breath.'),
        ('Night', 'Rest', 'Obi can follow your rest through the night, with no lights or sounds.')]) + SEC_CLOSE
    h += sec_open('care', 'Our promise', 'Gentle by design.', '') + cards([
        ('No alarms', 'Calm, never alarming', 'Eka shows patterns in plain words. It does not send alerts or warnings.'),
        ('Not medical', 'Alongside your care', 'Eka is a wellness product. It does not replace your midwife, doctor or prenatal care.'),
        ('Yours', 'Private by default', 'Your data stays in your Unwanah account, and you choose who to share it with.')]) + SEC_CLOSE
    h += faq([('Is Eka a medical device?', 'No. Eka is a wellness product for calm check-ins on your own heart, breathing and rest. It is not a medical monitor and does not replace prenatal care. Always follow the advice of your midwife or doctor.'),
              ('Do I need Obi?', 'Yes. Eka is a belt that carries the Obi heart pod. If you already have Obi, you only need the belt.'),
              ('When can I wear it?', 'Eka is designed to be comfortable throughout pregnancy. We will share clear guidance when it is ready.'),
              ('When is it coming?', 'Eka is the last product in our plan, after Uwem, Ukeme and Obi. Join the list to hear first.')])
    h += next_products('eka.html')
    h += cta('Hear about Eka first.', 'Eka comes after Uwem, Ukeme and Obi. Join the list and we will tell you when it is ready.', [JOIN, ('Meet Obi', 'obi.html', 'btn-g')])
    return h + FOOT

def page_sauti():
    h = head('Unwanah Sauti · Clinical stethoscope', 'Unwanah Sauti is a digital stethoscope in development for clinicians, designed to capture heart and lung sounds including those below human hearing.', 'sauti.html') + navbar('sauti.html')
    h += hero('Unwanah Clinical · For clinicians', 'Hear what<br>you cannot hear.', 'The Unwanah Sauti stethoscope',
              'Sauti means sound in Swahili. A digital stethoscope in development for doctors and nurses. Everything lives in one kola-shaped chestpiece with a screen, so you can listen as usual and also see sounds that sit below human hearing.',
              'assets/p/sauti-hero.jpg', 'Unwanah Sauti stethoscope chestpiece with a screen showing an orange listening arc',
              ('In development · Not for sale', 'clin'), [('Ask about a clinical pilot', 'index.html#join', 'btn-o'), ('See how it works', '#how', 'btn-g')])
    h += subnav('Unwanah Sauti', [('how', 'How it works'), ('signal', 'Below hearing'), ('explode', 'Inside'), ('design', 'Design'), ('clinical-app', 'Clinical app'), ('path', 'Path to clinic'), ('faq', 'FAQ')])
    h += fits('Heart core, clinical', 'Sauti is the same heart core, built into a stethoscope for clinicians, with its own clinical app.', [('Obi', 'obi.html')])
    h += stats([('<em>1</em> chestpiece', 'all the electronics, no middle box'), ('<em>Screen</em>', 'shows the sound as you listen'), ('<em>Record</em>', 'and share to the clinical app'), ('<em>510(k)</em>', 'FDA clearance planned')])
    h += flow([('heart', 'Place the chestpiece', 'Use it like any stethoscope. The finger grip keeps it steady on the chest.'),
               ('ear', 'Listen as usual', 'Tubing and earpieces work the way clinicians expect, with optional amplification.'),
               ('screen', 'See the sound', 'The screen shows the sound wave, including slow sounds below the range of hearing.'),
               ('share', 'Record and share', 'Save a recording to the Unwanah Clinical app and add it to the patient notes.')],
              title='Listen, see and record.', lede='Sauti keeps the familiar stethoscope routine and adds a screen and recording.')
    h += wave('steth', 'Below hearing', 'Half of the signal is silent.', 'Some slow chest sounds and movements sit below the range of human hearing. Sauti is designed to capture them and show them on screen.',
              [('#FF7A2F', 'Sounds you can hear'), ('#5BC8F5', 'Slow sounds below hearing')])
    h += seq('explode', 'assets/sauti/explode/f_###.jpg', 48, 'One chestpiece. Everything inside.', [
        ('l', 0.04, 0.2, '01', 'Screen', 'A small screen with an orange listening ring and the live sound wave.'),
        ('r', 0.2, 0.34, '02', 'Main board', 'A low-power Bluetooth chip that sends recordings to the clinical app.'),
        ('l', 0.34, 0.48, '03', 'Rechargeable battery', 'Charges on the same four-lobed base as the rest of the family.'),
        ('r', 0.48, 0.64, '04', 'Microphone and body', 'A microphone designed to hear from very slow sounds up into the normal listening range, in a body with a sealed, wipe-clean diaphragm.'),
        ('l', 0.68, 1.01, '05', 'No box on the tubing', 'All of it closes back into the kola-shaped chestpiece.')], vh=480)
    h += split('design', 'Design', 'No box in the middle.', ['Many digital stethoscopes add a bulky electronics box on the tubing. Sauti keeps everything inside a slim, four-lobed chestpiece shaped after the kola nut, with a finger grip on the side.'],
               'assets/p/sauti-side.jpg', 'Sauti chestpiece from the front and the side', ['Screen in the chestpiece', 'Finger grip for a steady hold', 'Classic tubing and earpieces'], ar='4/3')
    h += sec_open('gallery', 'Up close', 'A familiar tool, refined.', '') + '<div class="gallery" style="--c:2;--ar:10/9">' + ''.join(
        f'<figure class="reveal d{i}"><img src="{s}" alt="{E(a)}" loading="lazy"><figcaption>{E(c)}</figcaption></figure>' for i, (s, a, c) in enumerate([
            ('assets/p/sauti-full.jpg', 'The full Sauti stethoscope with tubing and earpieces', 'The full stethoscope'), ('assets/p/sauti-hero.jpg', 'The Sauti chestpiece and screen', 'Chestpiece and screen')])) + '</div>\n' + SEC_CLOSE
    h += sec_open('clinical-app', 'Unwanah Clinical', 'A separate app for clinicians.', 'Clinical recordings live in their own app and their own secure store, separate from the consumer Unwanah app.', light=True) + cards([
        ('Record', 'Save a listen', 'Capture a recording with one press and label where on the body it was taken.'),
        ('Review', 'See it again', 'Play back the sound and the wave, slow it down, and compare with earlier visits.'),
        ('Share', 'With the care team', 'Add recordings to patient notes and share with colleagues, with access controls.')]) + SEC_CLOSE
    h += sec_open('path', 'Path to clinic', 'How Sauti gets to clinicians.', 'Sauti is a medical device, so it follows a different path from our wellness products.') + cards([
        ('Today', 'In development', 'Sauti is a design concept in development. It is not cleared by the FDA and is not for sale.'),
        ('Next', 'Quality system and testing', 'Building a medical quality system and testing the device for safety and performance.'),
        ('Then', 'FDA 510(k)', 'We plan to seek FDA 510(k) clearance, starting with listening, amplifying, recording and display.')]) + SEC_CLOSE
    h += faq([('Is Sauti available?', 'Not yet. Sauti is in development, has not been cleared by the FDA and is not available for sale.'),
              ('Who is it for?', 'Doctors, nurses and other clinicians. It is part of Unwanah Clinical, separate from our consumer wellness products.'),
              ('Does it replace my stethoscope routine?', 'It is designed to fit it. You listen through tubing and earpieces as usual, and the screen and recording are extras.'),
              ('Can our clinic take part in a pilot?', 'We are interested in talking with clinics about future pilots. Use the clinical pilot option on our contact form.')])
    h += next_products('sauti.html')
    h += cta('Talk to us about Sauti.', 'Interested in a future clinical pilot? Tell us about your practice.', [('Ask about a pilot', 'index.html#join', 'btn-o'), ('Explore the platform', 'platform.html', 'btn-g')])
    return h + FOOT

def page_platform():
    h = head('The Unwanah platform · One foundation, every device', 'One base, one core, one app. How the Unwanah family of breath and heart devices is built on one shared foundation.', 'platform.html') + navbar('platform.html')
    h += hero('The Unwanah platform', 'One seed.<br>Many devices.', 'Breath and heart, built on one foundation',
              'Like the kola nut, Unwanah is one seed with several lobes. Every device shares the same base, the same light, the same app, and where it makes sense, the same core.',
              'assets/p/family-kola.jpg', 'Unwanah heart pod and stethoscope on matching four-lobed bases with green light',
              None, [('Meet the products', '#products', 'btn-o'), JOIN[:2] + ('btn-g',)])
    h += subnav('Platform', [('products', 'Products'), ('shared', 'What is shared'), ('connect', 'How it connects'), ('lines', 'Two lines'), ('road', 'Roadmap')])
    h += stats([('<em>5</em>', 'devices in the plan'), ('<em>1</em> base', 'charges all of them'), ('<em>1</em> app', 'for the whole family'), ('<em>2</em> lines', 'wellness and clinical')])
    h += sec_open('products', 'The products', 'Closer to the source.', 'Breath and heart, not wrist. Each device reads the body where the signal begins.') + cards(
        [(k, n, p, img, alt, href, 'Explore') for href, (k, n, p, img, alt) in FAMILY.items()], 3) + SEC_CLOSE
    h += sec_open('shared', 'What is shared', 'Build once. Use everywhere.', 'Every Unwanah device is built from the same layers, so each new product is faster to make and easier to live with.', light=True) + \
        '<div class="pstack">' + ''.join(f'<div class="player reveal"><div><small>{E(a)}</small><h4>{E(b)}</h4></div><div class="chips">{"".join(f"<span>{E(c)}</span>" for c in cs)}</div></div>' for a, b, cs in [
            ('Hardware', 'One base and one light', ['Four-lobed kola base', 'Magnet ring and gold contacts', 'USB-C', 'Orange and green light language']),
            ('Modules', 'Two moving parts', ['Breath core: Uwem ↔ Ukeme', 'Heart pod: patch ↔ band ↔ Eka']),
            ('Firmware', 'One way to talk', ['One Bluetooth protocol', 'Signed updates', 'Same software base on every chip']),
            ('App', 'One place for everything', ['One Today screen', 'Scan a box to add a device', 'Calm, plain-language reads']),
            ('Clinical', 'Kept separate', ['Unwanah Clinical app', 'Separate secure data store', 'For clinicians only'])]) + '</div>\n' + SEC_CLOSE
    h += flow([('core', 'One breath core', 'The sensing core twists out of Uwem and slides into Ukeme.'),
               ('heart', 'One heart pod', 'Obi clicks into a patch, a chest band or the Eka belt.'),
               ('base', 'One base', 'Every device charges on the same four-lobed base.'),
               ('phone', 'One app', 'Everything shows up on one Today screen, one line per device.')],
              id_='connect', eyebrow='How it connects', title='Move the parts, keep the story.', lede='You buy sensors once and move them between devices, and all your readings land in one place.')
    h += split('base', 'The base', 'One base on the nightstand.', ['Every device sits on the same four-lobed base, shaped after the kola nut, with the same quiet green light. One cable, one place, the whole family.'],
               'assets/family.jpg', 'Unwanah devices on matching bases', ar='4/3')
    h += sec_open('lines', 'Two lines', 'Wellness at home. Clinical in the clinic.', '') + cards([
        ('Unwanah Wellness', 'For you and your family', 'Uwem, Ukeme, Obi and Eka. Calm reads on your breath, heart and rest, in plain words. Not medical devices.', 'assets/handheld-hero.jpg', 'Uwem breath handheld', 'uwem.html', 'Start with Uwem'),
        ('Unwanah Clinical', 'For clinicians', 'Unwanah Sauti, a digital stethoscope in development, with its own clinical app. Not yet cleared by the FDA and not for sale.', 'assets/p/sauti-full.jpg', 'Sauti stethoscope', 'sauti.html', 'About Sauti')], 2) + SEC_CLOSE
    h += sec_open('order', 'Order of release', 'One at a time.', 'We are building the family in this order.', light=True) + day([
        ('First', 'Unwanah Uwem', 'The breath handheld, and the core everything else builds on.'),
        ('Second', 'Unwanah Ukeme', 'The training mask that carries the Uwem core.'),
        ('Third', 'Unwanah Obi', 'The heart pod, with patch and chest band.'),
        ('Last', 'Unwanah Eka', 'The pregnancy belt that carries Obi.')]) + '<p class="note">Unwanah Sauti follows its own clinical path alongside these.</p>\n' + SEC_CLOSE
    h += sec_open('road', 'Where we are going', 'Breath first, then more.', 'One app that grows with new kinds of samples.') + day([
        ('Now', 'Breath', 'Uwem and Ukeme, reading the air you breathe out.'),
        ('Now', 'Heart', 'Obi and Eka at home, Sauti in the clinic.'),
        ('Next', 'Saliva', 'A second sample type, in the same app and on the same base.'),
        ('Later', 'Blood', 'A fuller picture of you, still in one calm place.')]) + SEC_CLOSE
    h += cta('Grow with Unwanah.', 'Join the early list, or ask for an investor briefing.', [JOIN, ('Investor briefing', 'index.html#join', 'btn-g')])
    return h + FOOT

for fn, f in [('uwem.html', page_uwem), ('ukeme.html', page_ukeme), ('obi.html', page_obi), ('eka.html', page_eka), ('sauti.html', page_sauti), ('platform.html', page_platform)]:
    (ROOT / fn).write_text(f())
    print('wrote', fn)
