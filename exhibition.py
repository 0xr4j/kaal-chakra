"""Chronological and thematic paths for the manuscript exhibition."""
import re
from html import escape
from readings import READINGS

VOLUMES = [
    ('Sṛṣṭi', 'Creation', 'Follow the opening of a creation account from its first line. A source for this chapter is still to be identified.', None),
    ('Kāla', 'Cycles of time', 'Yugas, kalpas and cosmic intervals. A passage with verifiable units is still needed.', None),
    ('Śruti', 'Vedic traditions', 'Begin with the invocation to Agni in the Ṛgveda.', 1),
    ('Brahmavidyā', 'The self and Brahman', 'Read a Māṇḍūkya passage across the boundary between two images.', 9),
    ('Itihāsa', 'The epics', 'Enter the Rāmāyaṇa through an invocation, then visit the Mahābhārata anthology.', 13),
    ('Purāṇa', 'Sacred narratives', 'Explore the surviving leaves of a Bhāgavata Purāṇa copy.', 42),
    ('Devatā', 'Divine forms', 'Open the Devīmāhātmya manuscript.', 43),
    ('Darśana', 'Philosophy', 'Compare how Advaita and Sāṃkhya discuss valid knowledge.', 21),
    ('Sādhanā', 'Practice', 'Study the Yoga manuscript beginning partway through the first section.', 37),
    ('Saṃskṛti', 'Art and culture', 'Trace a work on temple design, sculpture or performance to a particular manuscript. Source pending.', None),
    ('Itihāsa-lekhana', 'Documented history', 'Follow the surviving dated copies, in order, from the first image to the last.', '#time'),
    ('Paramparā', 'Living traditions', 'Contemporary practice needs present-day evidence. Manuscripts alone cannot document how every community worships today.', None),
]


def dated(books):
    return sorted((date[1], n) for n,b in enumerate(books,1)
                  if (date := re.search(r', ([0-9]{4})$', b['title'])))


def path(books, item, local):
    stops = []
    for date,n in dated(books):
        b = books[n-1]
        pos,where,sa,latin,hi,en,note = READINGS[b['ref'].split()[-1]]
        label,asset = b['scans'][pos]
        stops.append(f"""<article class="stop"><div><span class="year">{date}</span>
<h3>{escape(b['title'].rsplit(',',1)[0])}</h3>
<p lang="sa">{sa}</p><p>{en}</p><a class="under" href="{item(n)}">Read alongside the leaf　→</a></div>
<figure><a href="{local(asset)}" title="Enlarge scan"><img loading="lazy" width="600" height="480" src="{local(asset)}" alt="{escape(b['ref'])}, {escape(label)}"></a>
<figcaption class="meta">{escape(b['ref'])}　/　{escape(label)}　·　{where}</figcaption></figure></article>""")
    return f"""<section id="time" class="wrap"><span class="tag">Chronology　/　Dated copies</span>
<h2>Eight manuscripts across 223 years</h2><p class="lede">Each year dates a surviving copy. The works may be much older. Only titles with a single catalogue year appear here. Select an image to enlarge it or open the reading for Hindi, transliteration and source notes.</p>
{''.join(stops)}</section>"""


def vision(item):
    rows = []
    for i,(sa,title,desc,n) in enumerate(VOLUMES,1):
        link = item(n) if isinstance(n,int) else n
        action = f'<a href="{link}">Explore　↗</a>' if link else '<span>Planned</span>'
        if i == 5:
            action += f'　<a href="{item(17)}">Mahābhārata ↗</a>'
        rows.append(f'<article><span class="tag">{i:02}　/　{sa}</span><h3>{title}</h3><p>{desc}</p>{action}</article>')
    return f"""<section id="volumes" class="light"><div class="wrap">
<span class="tag">The grand vision　/　Twelve volumes</span><h2>From creation to living traditions</h2>
<p>The volumes form a reading plan. Each active chapter leads to a source or a group of sources. Planned chapters stay open until suitable evidence is available.</p>
<div class="volumes">{''.join(rows)}</div></div></section>"""


def sequence(n,books,item):
    order = [i for date,i in dated(books)]
    if n not in order:
        return ''
    i = order.index(n)
    prev = f'<a href="{item(order[i-1])}">← Earlier copy</a>' if i else ''
    nxt = f'<a href="{item(order[i+1])}">Next dated copy →</a>' if i+1<len(order) else ''
    return f'<div class="controls sequence">{prev}<a href="index.html#time">Chronology　{1+i} / {len(order)}</a>{nxt}</div>'


def gallery(b,plates,local):
    images = [(label,u) for label,u in b['scans'] if u in plates]
    if len(images)<2:
        return ''
    cards = ''.join(f'<a href="{local(u)}"><img loading="lazy" alt="Scan {escape(label)}" src="{local(u)}"><span>{escape(label)}　↗</span></a>' for label,u in images)
    return f'<section class="gallery"><h3>Selected plates</h3><div class="strip">{cards}</div></section>'
