import re, json, html, pathlib
SRC = pathlib.Path('/home/claude/wn/project')
OUT = pathlib.Path('/home/claude/wn-site')
LOGO_URL = 'https://worknouveau.co/wp-content/uploads/2025/08/Work-Nouveau-Logo-copy-Angela-Smith.png'
EMAIL = 'mark@2516technologies.com'

PALETTES = [
 dict(id='navy-gold', name='Navy & Gold', n=1, mood='Her current look: formal, established, quietly luxurious.', base='#101A36', accent='#D4A64A', light='#F4EFE6', support='#B9C4D8', ink='#0B1224'),
 dict(id='forest-brass', name='Forest & Brass', n=2, mood='Grounded and calm. Feels natural and trustworthy, and suits her Asheville base.', base='#12332B', accent='#C9A04F', light='#F4EFE3', support='#A9C2B0', ink='#0B1F1A'),
 dict(id='plum-champagne', name='Plum & Champagne', n=3, mood='Richer and more creative. Distinctive among HR firms.', base='#2E1A33', accent='#E0C193', light='#F8F1EA', support='#C79AB4', ink='#1B0F1E'),
 dict(id='ink-terracotta', name='Ink & Terracotta', n=4, mood='Warm, modern and energetic. Pairs well with the playful layout.', base='#1D1D22', accent='#E07A5A', light='#F7F0E8', support='#EBC27E', ink='#141417'),
 dict(id='oxblood-sand', name='Oxblood & Sand', n=5, mood='Confident and bold, with an editorial feel.', base='#4A1220', accent='#D9B48C', light='#F9F2EA', support='#C46A77', ink='#2A0A12'),
 dict(id='slate-marigold', name='Slate & Marigold', n=6, mood='Fresh and approachable, but still professional.', base='#2B4560', accent='#F0B65B', light='#F5F1EA', support='#B2C8B1', ink='#1A2B3C'),
]
SITES = [
 dict(id='a', file='site-a.html', src='Main.dc.html', name='Editorial Gold', label='Option A', blurb='Warm cream and navy with a gold accent. Arched founder photo, pill buttons with an offset shadow, and a floating nav. Closest to Amanda Goetz and Kathryn Minshew.', fonts='Fraunces + DM Sans'),
 dict(id='b', file='site-b.html', src='OptionB.dc.html', name='Bold Navy', label='Option B', blurb='Big confident headlines, hard-shadow buttons, a tilted ticker of her five values and numbered service tiles. Takes the energy of the Stacey Tank concept without the clutter.', fonts='Bricolage Grotesque + Inter'),
 dict(id='c', file='site-c.html', src='OptionC.dc.html', name='Playful Collage', label='Option C', blurb='Photo pills inside the headline, arch and blob shapes, tilted tags and a rotated logo band. The most personality and the least corporate.', fonts='DM Serif Display + Outfit'),
]
LOGOS = [
 (1,'Quiet Luxury Wordmark','Spaced serif capitals with a hairline and diamond. The most formal and closest to her current feel.'),
 (2,'Seal Monogram','An italic WN inside a double ring, like a stamp or crest. Works as a stamp, favicon and social avatar.'),
 (3,'Modern Line Monogram','A W and N drawn as one continuous line beside a light sans wordmark. The most contemporary option.'),
 (4,'Signature Script','A handwritten-style name with a swash underline. Warmer and more personal; suits a founder-led brand.'),
 (5,'Arc Monogram','Italic WN under a fine arc, with spaced wordmark and a small .co. Redrawn from the ChatGPT concept.'),
 (6,'One-Line Serif','A single-line WorkNouveau.co serif wordmark. Simple and web-first. Redrawn from the ChatGPT concept.'),
 (7,'Bold WN','Heavy geometric WN with a spaced WORKNOUVEAU.CO beneath. Redrawn from the ChatGPT concept.'),
 (8,'Script Arc','Script Wn under an arc with a serif wordmark. Redrawn from the ChatGPT concept.'),
]
VB = {1:'0 0 400 120',2:'0 0 300 300',3:'0 0 470 120',4:'0 0 420 150',5:'0 0 300 300',6:'0 0 420 100',7:'0 0 400 140',8:'0 0 300 300'}

# --- logo symbols (flat, currentColor) ---
lp = (SRC/'LogoPalettes.dc.html').read_text()
m = re.search(r'<svg width="0" height="0".*?</svg>', lp, re.S)
SYMBOLS = m.group(0)
assert SYMBOLS.count('<symbol')==8

def e(s): return html.escape(s, quote=True)

# --- presenter.js ---
data = dict(palettes=PALETTES, sites=[dict(id=s['id'],file=s['file'],name=s['name'],label=s['label']) for s in SITES],
            logos=[dict(n=n,name=nm) for n,nm,_ in LOGOS], email=EMAIL)
js = (OUT/'assets/presenter.tpl.js').read_text().replace('/*DATA*/null', json.dumps(data))
(OUT/'assets/presenter.js').write_text(js)

# --- shared head ---
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Jost:wght@300;400;500;600&family=Pinyon+Script&display=swap" rel="stylesheet">'
def head(title, extra=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
{extra}
<link rel="stylesheet" href="assets/styles.css">
<script src="assets/presenter.js"></script>
'''

# --- site pages ---
COLOR_MAP = {
 'main': {'0E1F3A':'var(--base)','C9A24D':'var(--accent)','FFFDF8':'var(--surface)','E4D8BF':'var(--line)','F6F1E7':'var(--light)','EADFC8':'var(--tint)','D9CBAA':'var(--line)','8A6A22':'var(--accent-deep)','EFE6D3':'var(--tint)','5B6678':'var(--muted)','4A5568':'var(--muted)'},
 'b': {'0B1A33':'var(--base)','D4A64A':'var(--accent)','FAF7F2':'var(--light)','F3D9CF':'var(--support-soft)','7A5A12':'var(--accent-deep)','D9B8A8':'var(--support-soft-2)','5B6678':'var(--muted)','1B2E50':'var(--base-lift)'},
 'c': {'13233F':'var(--base)','FFF6E5':'var(--light)','F2B544':'var(--accent)','E8664A':'var(--support)','CFC8F2':'var(--support-soft)','F6B8A6':'var(--accent-soft)','BFE0D2':'var(--support-soft-2)','E9D7B5':'var(--line)','2A3C5E':'var(--base-lift)','5B6678':'var(--muted)'},
}
RGBA = {'14,31,58':'--base','11,26,51':'--base'}
def convert(txt, key):
    cmap = COLOR_MAP[key]
    def hexrep(mm):
        h = mm.group(1).upper()
        return cmap.get(h, mm.group(0))
    txt = re.sub(r'#([0-9A-Fa-f]{6})\b', hexrep, txt)
    def rg(mm):
        r,g,b,a = mm.group(1),mm.group(2),mm.group(3),mm.group(4)
        k = f'{r},{g},{b}'
        if k in RGBA:
            pct = round(float(a if a.startswith('0') or a.startswith('.') else a)*100) if True else 0
            return f'color-mix(in srgb, var(--base) {pct}%, transparent)'
        return mm.group(0)
    txt = re.sub(r'rgba\((\d+),(\d+),(\d+),\s*(\.?\d*\.?\d+)\)', lambda mm: rg(mm), txt)
    return txt

def build_site(s, key):
    src = (SRC/s['src']).read_text()
    helm = re.search(r'<helmet>(.*?)</helmet>', src, re.S).group(1)
    body = re.search(r'</helmet>(.*?)</x-dc>', src, re.S).group(1)
    helm = convert(helm, key); body = convert(body, key)
    # logo always sits on a fixed navy chip, whatever the palette
    def chipfix(mm):
        tag = mm.group(0)
        return tag.replace('var(--base)', 'var(--navy-chip)')
    body = re.sub(r'<a[^>]*>\s*<img[^>]*Work-Nouveau-Logo[^>]*>', chipfix, body)
    body = re.sub(r'<div[^>]*>\s*<img[^>]*Work-Nouveau-Logo[^>]*>', chipfix, body)
    if key=='b':
        body = body.replace('<a href="#"><img src="'+LOGO_URL, '<a href="#" style="display:inline-flex;background:var(--navy-chip);border-radius:999px;padding:6px 18px"><img src="'+LOGO_URL,1)
    page = head(f"{s['label']}: {s['name']} | Work Nouveau", helm) + '</head>\n<body data-page="'+s['id']+'">\n' + body + '\n</body>\n</html>\n'
    (OUT/s['file']).write_text(page)
for s,k in zip(SITES,['main','b','c']): build_site(s,k)

# --- overview + logos ---
def sw(p): return ''.join(f'<i style="background:{p[k]}"></i>' for k in ['base','accent','light','support','ink'])
def sw_labels(): return '<div class="sw-labels">'+''.join(f'<span><b>{k}</b></span>' for k in ['Base','Accent','Light','Support','Ink'])+'</div>'

def logo_card(n, nm, desc, wide=False):
    vb = VB[n]
    return f'''<div class="lg" data-card="logo:{n}">
<div class="tile"><svg viewBox="{vb}" style="{'width:100%;max-width:260px' if vb.split()[2]!='300' else 'height:150px'}" role="img" aria-label="{e(nm)}"><use href="#lg{n}"/></svg></div>
<div class="tile light"><svg viewBox="{vb}" style="{'width:100%;max-width:200px' if vb.split()[2]!='300' else 'height:84px'}" role="img" aria-label="{e(nm)} on light"><use href="#lg{n}"/></svg></div>
<h3>{n} · {e(nm)}</h3><p>{e(desc)}</p>
<button class="btn" data-pick="logo:{n}">Choose logo {n}</button></div>'''

site_cards = ''
for s in SITES:
    site_cards += f'''<div class="card" data-card="site:{s['id']}">
<a class="preview" href="{s['file']}" aria-label="Open {s['label']}"><iframe src="{s['file']}" title="{s['label']} preview" loading="lazy" tabindex="-1"></iframe></a>
<div class="card-body"><div class="eyebrow" style="margin:0">{s['label']}</div><h3>{s['name']}</h3><p>{e(s['blurb'])}</p><div class="meta">Type: {s['fonts']}</div>
<div class="card-actions"><a class="btn ghost" href="{s['file']}">Open full site</a><button class="btn" data-pick="site:{s['id']}">Choose {s['label']}</button></div></div></div>'''

pal_cards = ''
for p in PALETTES:
    pal_cards += f'''<div class="pal" data-card="palette:{p['id']}"><h3>{p['n']} · {e(p['name'])}</h3><p>{e(p['mood'])}</p>
<div class="sw">{sw(p)}</div>{sw_labels()}
<div class="pal-demo" style="background:{p['base']};color:{p['light']}"><div>Fractional HR for founders</div><span style="background:{p['accent']};color:{p['ink']}">Book a call</span><span style="border:1.5px solid {p['support']};color:{p['support']}">Learn more</span></div>
<button class="btn" data-pick="palette:{p['id']}">Use this palette</button></div>'''

logo_cards = ''.join(logo_card(n,nm,d) for n,nm,d in LOGOS)

index = head('Work Nouveau: Website, Palette & Logo Options') + f'''{FONTS}
<link rel="stylesheet" href="assets/overview.css">
</head>
<body class="ov" data-page="index">
{SYMBOLS}
<div class="wrap">
<div class="top"><a class="chip" href="index.html"><img src="{LOGO_URL}" alt="Work Nouveau"></a><small>Prepared by 2516 Technologies for Angela M. Smith</small></div>
<div class="hero"><div class="eyebrow">Brand and website options</div>
<h1>Choose your new look</h1>
<p>Three website directions, six color palettes and eight logos. Pick one of each. The palette you choose recolors the whole page, and every site preview, so you can see it live.</p>
<div class="steps"><a class="step-pill" href="#websites"><b>1</b>Website</a><a class="step-pill" href="#palettes"><b>2</b>Palette</a><a class="step-pill" href="#logos"><b>3</b>Logo</a><a class="step-pill" href="#picks"><b>4</b>Send your picks</a></div></div>
</div>

<section class="section" id="websites"><div class="wrap">
<div class="eyebrow">Step 1</div><h2>Pick a website direction</h2>
<p class="lead">All three use the photos already on worknouveau.co and follow the references you shared (Amanda Goetz, Stacey Tank, Kathryn Minshew). Open any one to scroll the whole homepage.</p>
<div class="grid3">{site_cards}</div></div></section>

<section class="section" id="palettes"><div class="wrap">
<div class="eyebrow">Step 2</div><h2>Pick a color palette</h2>
<p class="lead">Select one and this page and every preview above change to match. The logo always stays on a navy chip, as on your current site.</p>
<div class="grid-pal">{pal_cards}</div></div></section>

<section class="section" id="logos"><div class="wrap">
<div class="eyebrow">Step 3</div><h2>Pick a logo</h2>
<p class="lead">Logos 1 to 4 are new directions. Logos 5 to 8 are redrawn from the ChatGPT concepts as recolorable vectors, so they are close but not exact copies. Each is shown in your selected palette. <a href="logos.html" style="text-decoration:underline">See them larger, with your current logo and the original concept sheet.</a></p>
<div class="grid-logo">{logo_cards}</div></div></section>

<section class="section" id="picks"><div class="wrap">
<div class="picks"><div><div class="eyebrow">Step 4</div><h2>Your selections</h2><p style="margin:12px 0 0;font-size:17px;line-height:1.55">Your choices save in this browser. When you are happy, send them to Mark.</p>
<div class="row-actions"><a class="btn" data-mail href="#">Email my picks</a><button class="btn ghost" data-copy>Copy my picks</button><button class="btn ghost" data-reset>Start over</button></div></div>
<ul data-summary></ul></div>
<div class="foot">Images load from worknouveau.co, so open this page with an internet connection.</div>
</div></section>
</body>
</html>
'''
(OUT/'index.html').write_text(index)

logos_page = head('Logo options | Work Nouveau') + f'''{FONTS}
<link rel="stylesheet" href="assets/overview.css">
</head>
<body class="ov" data-page="logos">
{SYMBOLS}
<div class="wrap">
<div class="top"><a class="chip" href="index.html"><img src="{LOGO_URL}" alt="Work Nouveau"></a><a class="btn ghost" href="index.html">Back to overview</a></div>
<div class="hero"><div class="eyebrow">Step 3</div><h1>Eight logos</h1><p>Shown in your selected palette. Use the palette button in the bar below to try the others.</p></div>
</div>
<section class="section"><div class="wrap"><div class="grid-logo">{logo_cards}</div></div></section>
<section class="section"><div class="wrap"><h2>For reference</h2>
<p class="lead">Your current logo, and the ChatGPT concept sheet that logos 5 to 8 were redrawn from.</p>
<div class="grid3" style="grid-template-columns:1fr 2fr"><div><h3 style="font-size:24px;margin-bottom:6px">Current logo</h3><div class="ref"><img src="{LOGO_URL}" alt="Current Work Nouveau logo"></div></div>
<div class="concept"><img src="assets/concept-set.png" alt="ChatGPT logo concept sheet"></div></div>
<div class="foot"></div></div></section>
</body>
</html>
'''
(OUT/'logos.html').write_text(logos_page)
print('built')
