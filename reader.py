"""One ordered edition for the web reader and the repository."""
from html import escape
from journey import CHAPTERS
from epics import EPICS

from purana import ORIGINS
from ocean import OCEAN
from rescues import GAJENDRA, PARASU
from family import DAKSHA, PARVATI
from gatekeepers import GATE
from devotion import DHRUVA, PRAHLADA, NARASIMHA
from lineage import LINEAGE, HYMN

ORDER = CHAPTERS + ORIGINS[:2] + [
    DAKSHA, PARVATI, DHRUVA, GATE, PRAHLADA, NARASIMHA, ORIGINS[2], GAJENDRA
] + OCEAN + [LINEAGE[0], PARASU, LINEAGE[1]] + EPICS
BASE = 'https://0xr4j.github.io/kaal-chakra/'
STEPS = ['Creation', 'Other hymns', 'Cosmic cycles', 'Three names', 'First Manu', 'Dakṣa and Satī', 'Pārvatī', 'Dhruva', 'Jaya and Vijaya', 'Prahlāda', 'Narasimha', 'Manvantaras', 'Gajendra', 'Churning', 'Matsya', 'Vāmana', 'Paraśurāma', 'Solar dynasty', 'Rāma’s journey', 'Arjuna’s choice', 'Transmission']


BRANCHES = [
    ('Prasūti · daughter of Manu', [DAKSHA, PARVATI]),
    ('Uttānapāda · son of Manu', [DHRUVA]),
    ('Diti’s sons and grandson', [GATE, PRAHLADA, NARASIMHA]),
    ('Fourth Manu · Tāmasa', [GAJENDRA]),
    ('Jamadagni’s household', [PARASU]),
]


def family_map():
    lines = []
    for name, chapters in BRANCHES:
        links = ' → '.join(f'<a href="{c.slug}.html">{c.heading}</a>' for c in chapters)
        lines.append(f'<div><span>{name}</span><strong lang="hi">{links}</strong></div>')
    return '<div class="families">' + ''.join(lines) + '</div>'


def render(page, books, local, root, dial):
    count = sum(len(c.entries) for c in ORDER)
    menu = ''
    md = ['# कालचक्र · Kaal Chakra', '', '**[Start at creation]('+BASE+'srishti.html)　·　[Open the website]('+BASE+')　·　[Manuscript library](CATALOGUE.md)**','',
          'What was there before the first day? Why does Brahmā descend a lotus stem? How does Dhruva’s search for a seat lead to the stars? How does a serpent that turns a mountain come to tow a boat? Follow Hindu sacred narratives from the creation hymns to the epics, then trace the surviving texts to the present.','',
          '## Read in order','', 'The first Manu’s children lead to parallel family stories. Book VII follows Prahlāda’s family separately. Chapter numbers give the reading order where the texts do not establish a common timeline. Each chapter links to the photographed leaves. Read in English or Hindi. The short Sanskrit excerpts omit pitch marks and normalize spacing. The readings are editorial drafts.','']
    md.extend([f'[Companion reading · Daśāvatāra in Jayadeva’s order]({BASE}dashavatara.html)', ''])
    md.extend(['## Families and episodes', ''])
    for name, branch in BRANCHES:
        links = ' → '.join(f'[{c.heading}]({BASE}{c.slug}.html)' for c in branch)
        md.append(f'- {name} · {links}')
    md.extend(['', '## Chapter guide', ''])
    for idx,c in enumerate(ORDER + [HYMN]):
        companion = c is HYMN
        number = '✦' if companion else f'{idx+1:02}'
        step = 'Companion hymn' if companion else STEPS[idx]
        marker = 'Companion hymn' if companion else f'Chapter {number} of {len(ORDER):02}'
        path = c.slug+'.html'
        entry = c.entries[0]
        asset = local(books[entry.book-1]['scans'][entry.scan][1])
        menu += f"""<a class="chapter" href="{path}"><b>{number}</b><div><span class="tag">{c.heading}　/　{step}</span><h3>{c.name}</h3><p>{c.intro}</p></div>
<img src="{asset}" alt="" loading="lazy"><span>↗</span></a>"""
        md.extend([f'### {number}　[{c.heading} · {c.name}]({BASE}{path})','',c.intro,''])
        cards = ''
        for i,v in enumerate(c.entries,1):
            b = books[v.book-1]
            label,uid = b['scans'][v.scan]
            scan = local(uid)
            ref = f"{b['ref']} · {label}"
            md.append(f'- [{v.title}]({BASE}{path}#p{i}) — {v.citation} · [scan](docs/{scan})')
            cards += f"""<article class="scene" id="p{i}"><div>
<span class="tag">{i:02}　/　{v.citation}</span><h2>{v.title}</h2>
<p class="original" lang="sa">{v.sanskrit}</p>
<p class="english">{v.english}</p><p class="hindi" lang="hi">{v.hindi}</p></div>
<figure><a href="{scan}" target="_blank" rel="noopener"><img loading="lazy" src="{scan}" alt="{escape(ref)}"></a>
<figcaption><strong>{v.lines}</strong><br>{escape(ref)}<br>
<a href="{scan}">Enlarge scan ↗</a>　<a href="{b['url']}">Library record ↗</a>　<a href="ms-{v.book:02}.html#folios">Full sequence</a></figcaption></figure></article>"""
        md.extend(['',c.boundary,''])
        if idx==0:
            md.extend(['![Ṛgveda 10.129 on 118v and 119r](docs/'+asset+')','',f'[Penn Libraries, Item 48]({books[44]["url"]}) · The final words continue on [119v](docs/{local(books[44]["scans"][119][1])}).',''])
        nxt = ORDER[idx+1] if idx+1<len(ORDER) else None
        prev = ORDER[idx-1] if idx else None
        back = f'{prev.slug}.html' if prev else 'index.html#time'
        onward = f'{nxt.slug}.html' if nxt else 'library.html'
        dest = nxt.name if nxt else 'Open the manuscript library'
        if companion:
            back, onward, dest = 'index.html#time', 'manthan.html', 'Read the churning'
        chapters = ''.join(f'<a href="{k.slug}.html" {"aria-current=page" if k==c else ""}>{j:02} {STEPS[j-1]}</a>' for j,k in enumerate(ORDER,1))
        page(path,c.name,f"""<div class="wrap book"><details class="contents"><summary>{number}　{step}　 ·　 All chapters ＋</summary><div class="chapnav">{chapters}</div></details>
<a class="song" href="index.html#families">कथा शाखाएँ　/　Families ↗</a>　　 <a class="song" href="dashavatara.html">दशावतार　/　Ten forms ↗</a>
<section class="bookhead"><span class="tag">{marker}　/　{c.heading}</span><h1>{c.name}</h1><p>{c.intro}</p></section>
<div class="switch"><span>Editorial readings · select a leaf to inspect it</span><label><input type="checkbox"> हिन्दी पहले</label></div>
{cards}<section class="bridge"><span class="tag">Between chapters</span><p>{c.boundary}</p>
<div class="row"><a href="{back}">← Back</a><a class="btn" href="{onward}">{dest}　→</a></div></section></div>""")
    md.extend(['## How to read the evidence','',
      'The opening hymns offer different accounts. Their order here is a reading choice. The manuscript proves that a passage appears in a copy. It cannot by itself establish an event’s historical date. The sequence follows selected manvantaras, then a royal lineage. The hymn is a parallel reading. Many generations, the full yuga narratives and much of the post-war period remain to be covered.','',
      '[Source policy](SOURCES.md) · [Twelve-volume plan]('+BASE+'library.html#volumes) · [Advaita and other schools]('+BASE+'library.html#philosophy)','',
      '## Build locally','',
      'Use Python 3.10 or later. Run `python build.py`, `python catalogue.py --guide` and `python verify.py`. Open `docs/index.html`. The linked library records and uncached images need internet access.','',
      'Project author · [Raj Jha](https://github.com/0xr4j)',''])
    (root/'README.md').write_text('\n'.join(md),encoding='utf8')
    front = local(books[44]['scans'][118][1])
    page('index.html','From creation to the present',f"""
<div class="wrap"><div class="hero"><div class="intro"><span class="tag">सृष्टि से आज तक　/　A reading journey</span>
<h1>Kaal<br><em>Chakra</em></h1><p>Before day and night, who could have witnessed the beginning?</p>
<a class="btn" href="srishti.html">Begin with creation　→</a><a class="under" href="#time">All chapters</a></div>
<figure class="art">{dial()}<a href="srishti.html"><img src="{front}" alt="The Nāsadīya hymn, handwritten with red accents"></a>
<figcaption class="tag">Ṛgveda 10.129　/　118v–119r　·　Item 48</figcaption></figure></div>
<div class="bar"><span><b>{len(ORDER):02}</b> chapters</span><span><b>{count}</b> readings</span><span><b>03</b> creation hymns</span><span><b>{len(books)}</b> manuscripts in the library</span></div>
<section id="time"><span class="tag">The reading order　/　कथा क्रम</span><h2>From the first question to today</h2>
<p class="lede">Start with three accounts of creation. Follow the first Manu’s family to Satī and Dhruva. Enter Prahlāda’s court, then trace the fourth, sixth and seventh Manus. From there the road leads to Ayodhyā and Kurukṣetra.</p>
<div class="thread"><a href="manu.html">01 · Svāyambhuva</a><a href="gajendra.html">04 · Tāmasa</a><a href="manthan.html">06 · Cākṣuṣa</a><a href="matsya.html">07 · Vaivasvata</a><a href="dashavatara.html">✦ Daśāvatāra ↗</a></div><section id="families"><span class="tag">कथा शाखाएँ　 /　 Families and episodes</span>
<p>Numbers above identify Manus. Follow each family below in story order. Separate rows can overlap in time.</p>{family_map()}</section>
<p class="tag">Complete chapter guide　/　पठन क्रम</p>
{menu}</section></div>
<section class="light" id="sources"><div class="wrap"><span class="tag">Beyond the story</span><h2>Check the words yourself</h2>
<p>Each reading links to the handwritten page. The short Sanskrit excerpts use normalized spelling and omit Vedic pitch marks. English and Hindi retellings await independent review. A manuscript can show what a text says. Dating a historical event requires separate evidence.</p>
<div class="routes"><a id="archive" href="library.html#archive">Manuscript library ↗</a><a id="philosophy" href="library.html#philosophy">Schools of philosophy ↗</a><a id="volumes" href="library.html#volumes">Twelve-volume plan ↗</a><a id="read" href="library.html#read">Other readings ↗</a></div></div></section>""")


STYLE = """
.chapter,.scene{display:grid;align-items:center;border-top:1px solid var(--line);padding:44px 0}
.chapter{grid-template-columns:7% 1fr 22% 4%;gap:4%;transition:background .35s}
.chapter:hover{background:#deae6009}
.chapter b{font:italic clamp(26px,4vw,62px) Georgia;color:var(--gold)}
.chapter h3{font-size:clamp(27px,3vw,46px);margin:10px 0}
.chapter p,.bookhead p,.bridge p{color:#cbc6b9;max-width:700px}
.chapter img{width:100%;height:145px;object-fit:cover;transform:rotate(-3deg);transition:transform .4s}
.chapter:hover img{transform:rotate(0) scale(1.05)}
.chapter>span{font-size:32px;color:var(--gold)}
.chapnav,.switch{display:flex;gap:16px;justify-content:space-between;align-items:center;flex-wrap:wrap;font:13px system-ui;color:#d5ccba;padding:20px 0}
.chapnav [aria-current]{color:var(--gold);border-bottom:1px solid}
.bookhead{padding:54px 0}.bookhead h1{font-size:clamp(49px,7vw,105px);max-width:980px}.bookhead p,.bridge p{font-size:22px}
.switch{position:sticky;top:0;background:#111714f7;z-index:3;padding:14px;border-top:1px solid var(--line)}
.switch label{cursor:pointer;color:var(--gold)}.switch input{accent-color:#be8645}
.scene{grid-template-columns:47% 47%;gap:6%;padding:72px 0;scroll-margin-top:85px}
.scene>div{display:flex;flex-direction:column;min-width:0}
.scene h2{font-size:clamp(33px,3.7vw,56px);margin:16px 0}
.original{font-size:clamp(23px,2vw,32px);color:var(--gold);margin:6px 0 20px;overflow-wrap:anywhere}
.hindi,.english{font-size:20px;line-height:1.72}
.hindi,.book:has(input:checked) .english{margin-top:20px;color:#bcb9ae;font-size:17px;order:2}
.book:has(input:checked) .hindi{order:1;font-size:21px;margin-top:0;color:#f4ecdc}
.scene figure{margin:0;min-width:0}.scene img{display:block;width:100%;max-height:64vh;object-fit:contain;cursor:zoom-in}
.scene figcaption{padding-top:14px;font:13px/1.9 system-ui;color:#c0b9ac}
.scene strong{color:var(--gold)}.scene figcaption a{text-decoration:underline;text-underline-offset:4px}
.bridge{border-top:1px solid var(--line)}.bridge p{margin:20px 0 36px}
@media(max-width:800px){.scene{grid-template-columns:1fr;gap:27px;padding:42px 0}.chapter{grid-template-columns:11% 1fr;align-items:start}.chapter img,.chapter>span,.switch>span{display:none}.bookhead{padding:25px 0}.chapnav{display:grid;grid-template-columns:1fr 1fr;gap:12px}.chapter p{font-size:16px}.scene img{max-height:none}.bar{flex-wrap:wrap}.bar span{width:45%}.chapter .tag{letter-spacing:1px}}
#families{padding:32px 0 46px;scroll-margin-top:90px}#families p{color:#c7bcaa;font:17px/1.55 Georgia,serif}.families{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:24px 36px;margin-top:30px}.families>div{padding-left:17px;border-left:1px solid #9e7947}.families span{font:16px Georgia,serif;color:#c7bcaa}.families strong{display:block;font:24px/1.7 serif;color:var(--gold);margin-top:7px}.families a:hover{text-decoration:underline}
.thread,.contents .chapnav{display:grid;grid-template-columns:repeat(auto-fit,minmax(175px,1fr));gap:1em;padding:22px 0}.thread a,.contents summary,.song{color:var(--gold);font:15px/1.6 Georgia,serif;cursor:pointer}.thread a{border-top:1px solid #987644;padding:16px 0}.thread a:hover,.song:hover{color:white}.contents{padding:22px 0 12px}.song{display:inline-block;margin-bottom:14px}.contents .chapnav a{padding:7px 0}
@supports(animation-timeline:view()){.scene,.chapter{animation:reveal ease-out both;animation-timeline:view();animation-range:entry 0% entry 25%}}
"""
