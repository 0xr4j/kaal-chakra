"""Check generated navigation, image references and source links offline."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from build import SITE as ROOT, books, item, picture, local, plates, reading
from catalogue import matches
from reader import ORDER, HYMN
import re


class Links(HTMLParser):
    def __init__(self,path):
        super().__init__()
        self.urls = []
        self.ids = set()
        self.feed(path.read_text(encoding='utf8'))

    def handle_starttag(self,tag,attrs):
        data = dict(attrs)
        if 'id' in data:
            assert data['id'] not in self.ids
            self.ids.add(data['id'])
        for key in ('href','src'):
            if key in data:
                self.urls.append(data[key])


pages = {p.name: Links(p) for p in ROOT.glob('*.html')}
for page,links in pages.items():
    for link in links.urls:
        url = urlsplit(link)
        if url.scheme:
            assert url.scheme in ('http','https')
            continue
        dest = url.path or page
        assert (ROOT/dest).is_file(),(page,link)
        if url.fragment:
            assert url.fragment in pages[dest].ids,(page,link)
for n,b in enumerate(books,1):
    links = pages[item(n)].urls
    assert item(n) in pages['library.html'].urls
    assert b['url'] in links
    assert b['url'].startswith('https://digitalcollections.library.upenn.edu/items/')
    assert all(picture(asset) in links for _,asset in b['scans'])
    if reading(b):
        assert b['scans'][reading(b)[0]][1] in plates
for asset in plates:
    data = (ROOT/local(asset)).read_bytes()
    assert data.startswith(bytes.fromhex('ffd8')) and data.endswith(bytes.fromhex('ffd9'))
assert list(matches('advaita')) and list(matches('प्रमाणम्'))
assert [c.slug for c in ORDER[3:-2]] == [
    'trimurti','manu','daksha','parvati','dhruva','jayavijaya','prahlada','narasimha',
    'manvantara','gajendra','manthan','matsya','vamana','parashurama','suryavamsha','ramayana']
assert len([v for v in HYMN.entries if v.book == 50]) == 10
assert len({c.slug for c in ORDER}) == len(ORDER)
assert all(b.slug + '.html' in pages[a.slug + '.html'].urls for a,b in zip(ORDER, ORDER[1:]))
for chapter in ORDER + [HYMN]:
    filename = chapter.slug+'.html'
    assert filename in pages['index.html'].urls
    for i,v in enumerate(chapter.entries,1):
        b = books[v.book-1]
        uid = b['scans'][v.scan][1]
        if 46 <= v.book <= 49 or v.book in (51,52):
            assert v.lines.split()[0] in [part.split()[0] for part in b['scans'][v.scan][0].split('-')], v.title
        assert uid in plates and local(uid) in pages[filename].urls
        assert f'p{i}' in pages[filename].ids and b['url'] in pages[filename].urls
for md in ('README.md','CATALOGUE.md'):
    for target in re.findall(r'\]\((docs/plates/[^)]+)\)', (ROOT.parent/md).read_text(encoding='utf8')):
        assert (ROOT.parent/target).is_file(), target
print(len(pages),'pages,',sum(len(b['scans']) for b in books),'indexed scans,',len(plates),'JPEGs checked offline.')
