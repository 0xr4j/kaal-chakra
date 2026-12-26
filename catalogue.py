"""Filter the collection locally and generate the GitHub catalogue."""
import argparse
from pathlib import Path
import re
import unicodedata
from build import books, ROOT, GUIDES, reading, local


def fold(value):
    return ''.join(c for c in unicodedata.normalize('NFD',value.casefold())
                   if not unicodedata.combining(c) or ord(c) > 0x900)


def matches(query):
    for n,b in enumerate(books,1):
        values = [b[k] for k in ('group','title','ref','language','collection')]
        values.extend([GUIDES.get(n,''),*(reading(b) or ())[1:]])
        text = fold(' '.join(values))
        if all(term in text for term in fold(query).split()):
            yield n,b


def guide():
    lines = ['# Manuscript catalogue','',
             'The order below follows the reading path, from Vedic material to philosophical and devotional works. A fragment counts as one witness. The scan totals include covers and blank leaves.','']
    group = None
    dates = []
    groups = list(dict.fromkeys(b['group'] for b in books))
    for n,b in sorted(matches(''),key=lambda pair: groups.index(pair[1]['group'])):
        if group != b['group']:
            group = b['group']
            lines += ['## '+group,'','| № | Library record | Language | Shelfmark | Scans | Offline plate |',
                      '|---|---|---|---|---|---|']
        title = b['title']
        url = b['url']
        scans = b['scans']
        label,asset = scans[reading(b)[0] if reading(b) else 1]
        lines.append(f"| {n:02} | [{title}]({url}) | {b['language']} | {b['ref']} | {len(scans)} | [{label.replace('[','(').replace(']',')')}](docs/{local(asset)}) |")
        date = re.search(r', ([0-9]{4})$',title)
        if date:
            dates.append((date[1],f"[{title.rsplit(',',1)[0]}]({url}) · {b['ref']}"))
    lines += ['','## Dated copies','',
              'Only records with a single year at the end of the library title appear below. Ranges and undated copies remain in the tables above. This is a chronology of copies, not a proposed date of composition.','']
    lines += [f'- **{year}** · {entry}' for year,entry in sorted(dates)]
    (ROOT/'CATALOGUE.md').write_text('\n'.join(lines)+'\n',encoding='utf8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('terms',nargs='*')
    parser.add_argument('--guide',action='store_true')
    options = parser.parse_args()
    if options.guide:
        guide()
    else:
        for num,book in matches(' '.join(options.terms)):
            print(f"{num:02}  {book['title']}  /  {book['ref']}  /  {book['url']}")
