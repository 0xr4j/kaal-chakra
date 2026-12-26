"""Generate a static manuscript reader. Requires only Python 3.10+."""
from pathlib import Path
from html import escape as esc
from uuid import UUID
import json
from design import STYLE, dial
from motion import MOTION
from agni import hymn
from exhibition import path, vision, sequence, gallery
from readings import READINGS, GUIDES

ROOT = Path(__file__).resolve().parent
books = json.loads((ROOT / 'catalogue.json').read_text(encoding='utf8'))
plates = {p.stem for p in (ROOT / 'plates').glob('*.jpg')}


def local(asset):
    return f'plates/{UUID(asset)}.jpg'


def picture(asset):
    if asset in plates:
        return local(asset)
    return f'https://iiif-images.library.upenn.edu/iiif/3/{UUID(asset)}/full/1800,/0/default.jpg'


def item(n):
    return f'ms-{n:02}.html'


def reading(b):
    return READINGS.get(b['ref'].split()[-1])


def page(name, title, inner):
    doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · Kaal Chakra</title><link rel="stylesheet" href="library.css"></head>
<body><header class="wrap"><nav><a class="brand" href="index.html"><span lang="sa">कालचक्र</span> Kaal Chakra</a>
<div><a href="index.html#time">Timeline</a><a href="index.html#volumes">Volumes</a><a href="index.html#read">Readings</a><a href="index.html#philosophy">Philosophy</a>
<a href="index.html#archive">Manuscripts</a></div></nav></header>
<main>{inner}</main><footer class="wrap"><a href="https://github.com/0xr4j/kaal-chakra">Kaal Chakra　/　Raj Jha</a>
<a href="index.html#sources">Sources &amp; method</a><a href="#">Back to top ↑</a></footer></body></html>"""
    (ROOT / name).write_text(doc, encoding='utf8')


def card(n, headline=None):
    b = books[n-1]
    r = reading(b)
    image = b['scans'][r[0] if r else 1][1]
    return f"""<a href="{item(n)}"><img loading="lazy" src="{local(image)}" alt="">
<span class="tag">{n:02}　/　{esc(GUIDES.get(n,b['group']))}</span>
<h3>{esc(headline or b['title'])}</h3><span class="meta">{b['language']}　·　{len(b['scans'])} scans　↗</span></a>"""


def home():
    total = sum(len(b['scans']) for b in books)
    featured = {26:'A shared invocation', 32:'Where does absence belong?', 35:'Counting the principles', 21:'What counts as knowledge?', 9:'This self is Brahman', 34:'Three kinds of suffering',
                1:'The first words to Agni', 13:'Before the story of Rāma', 18:'What weapons cannot cut', 29:'A salutation to Vyāsa'}
    routes = [(21,'Advaita Vedānta','Vedāntaparibhāṣā'),(29,'Madhva','Dvādaśastotra'),
              (31,'Nyāya','Nyāẏa Sūtra'),(33,'Vaiśeṣika','Vaiśeṣikasūtra'),
              (34,'Sāṃkhya','Tattvasamāsa'),(37,'Yoga','Patañjali'),
              (39,'Mīmāṃsā','Mīmāṃsānyāyaprakāśa'),(27,'Advaita commentaries','Vācaspati & Amalānanda')]
    groups = ''
    for g in dict.fromkeys(b['group'] for b in books):
        ids = [n for n,b in enumerate(books,1) if b['group']==g]
        groups += f'<details open><summary>{esc(g)}<small>{len(ids):02} items</small></summary><div class="grid">'
        groups += ''.join(card(n) for n in ids) + '</div></details>'
    page('index.html','Manuscript library',f"""
<div class="wrap"><div class="hero"><div class="intro"><span class="tag">An archive of Hindu manuscripts</span>
<h1>Kaal<br><em>Chakra</em></h1><p>Read the words in the hand that preserved them.</p>
<a class="btn" href="#time">Begin in 1658　→</a><a class="under" href="ms-01.html#agni">Read the hymn</a></div>
<figure class="art">{dial()}<a href="{item(1)}"><img src="{local(books[0]['scans'][1][1])}" alt="Two handwritten leaves of the Ṛgveda with red accents"></a>
<figcaption class="tag">Ṛgveda　·　1658　/　Penn Libraries　·　Item 54</figcaption></figure></div>
<div class="bar"><span><b>{len(books)}</b> manuscripts</span><span><b>{total:,}</b> indexed scans</span>
<span><b>{len(plates)}</b> offline plates</span><span><b>{len(READINGS)}</b> short readings</span></div>
</div>{path(books,item,local)}{vision(item)}<div class="wrap"><section id="read"><span class="tag">01　/　Read beside the leaf</span><h2>Ten lines of inquiry</h2>
<div class="grid">{''.join(card(n,t) for n,t in featured.items())}</div></section></div>
<section class="light" id="philosophy"><div class="wrap"><span class="tag">02　/　दर्शन</span>
<h2>Schools of thought</h2><p>How do we know something is true? Begin with a definition in Advaita Vedānta, then compare the numbered list in the Sāṃkhya manuscript. Each link opens a particular copy.</p>
<div class="routes">{''.join(f'<a href="{item(n)}">{a}<small>{b}　↗</small></a>' for n,a,b in routes)}</div></div></section>
<section class="wrap" id="archive"><span class="tag">03　/　The catalogue</span><h2>Manuscripts</h2>
<p class="meta">Browse by tradition. Dates refer to copies. The order is thematic. A manuscript may preserve only part of a work.</p><br>{groups}</section>
<section class="light" id="sources"><div class="wrap"><span class="tag">04　/　Evidence</span><h2>Start with the leaf.</h2>
<p>Each record follows a Penn Libraries image sequence. Its title, date and shelfmark identify the copy. Some records belong to the Jatindra Mohan Bhattacharjee Collection in Kolkata. A surviving copy may be centuries removed from composition.</p><br>
<p>Ten readings include editorial transcriptions and translations. The Ṛgveda reading expands into five verses. These drafts await independent checking. The other entries give you the images directly. Unshaded scan links require internet access.</p><br>
<a class="under" href="https://github.com/0xr4j/kaal-chakra/blob/main/SOURCES.md">Read the source policy ↗</a></div></section>""")


def record(n,b):
    scans = b['scans']
    r = reading(b)
    pos = r[0] if r else 1
    label, asset = scans[pos]
    note = '<p>Facsimile only. No transcription or translation has been supplied for this item.</p>'
    if r:
        _,where,sa,latin,hi,en,observation = map(str,r)
        note = f"""<span class="tag">Normalized excerpt · draft</span><p class="meta">{esc(where)}</p>
<h3 lang="sa">{esc(sa)}</h3><i>{esc(latin)}</i><p lang="hi">{esc(hi)}</p><p>{esc(en)}</p>
<aside><span class="tag">Reading note</span><p>{esc(observation)}</p><p class="meta">Editorial translations · independent review pending</p></aside>"""
    links = ''.join(f'<a class="{"saved" if uid in plates else "online"}" href="{picture(uid)}" target="_blank" rel="noopener">{esc(lab)}</a>'
                    for lab,uid in scans)
    page(item(n),b['title'],f"""
<div class="wrap"><div class="controls"><a href="index.html#archive">← Catalogue</a>
<a href="{item(n%len(books)+1)}">Next manuscript →</a></div>
<div class="record"><span class="tag">{n:02}　/　{esc(GUIDES.get(n,b['group']))}</span><h1>{esc(b['title'])}</h1>
<p class="meta">{esc(b['language'])}　·　{esc(b['collection'])}　·　{esc(b['ref'])}　·　<a href="{esc(b['url'])}">Penn Libraries record ↗</a></p></div>
<div class="study"><div><a href="{local(asset)}"><img src="{local(asset)}" alt="{esc(b['ref'])} · {esc(label)}"></a>
<div class="meta">Scan {pos+1} of {len(scans)}　/　{esc(label)}　·　<a class="under" href="{local(asset)}">Enlarge ↗</a></div></div>
<div>{note}<a href="#folios" class="btn">Browse all {len(scans)} scans ↓</a></div></div>{hymn(local(asset)) if n==1 else ''}{gallery(b,plates,local)}{sequence(n,books,item)}</div>
<section id="folios" class="light"><div class="wrap"><span class="tag">In library order</span><h2>Scan index</h2>
<p>Gold links open local images. Other scans open from Penn Libraries in a new tab. A single scan may contain several leaves. The letters r and v mark the front and back of a leaf.</p>
<div class="pages">{links}</div><br><a href="{esc(b['rights'])}" class="under">Image rights ↗</a></div></section>""")


if __name__ == '__main__':
    assert len({b['url'] for b in books}) == len(books)
    assert plates == {u for b in books for _,u in b['scans'] if u in plates}
    assert sum(bool(reading(b)) for b in books) == len(READINGS)
    (ROOT / 'library.css').write_text(STYLE+MOTION,encoding='utf8')
    home()
    for n,b in enumerate(books,1):
        record(n,b)
