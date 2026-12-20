import json, re
from pathlib import Path
from xml.etree import ElementTree as ET
from urllib.parse import urlsplit
root=Path('docs')
urls=[el.text for el in ET.parse(root/'sitemap.xml').findall('.//{*}loc')]
titles=set()
for f in root.glob('*.html'):
    if f.name=='404.html':continue
    t=f.read_text()
    assert t.count('<h1>')==1
    data=json.loads(re.search(r'application/ld\+json">(.*?)</script>',t)[1])
    urls.remove(data['url'])
    assert 'rel="canonical" href="'+data['url']+'"' in t
    titles.add(data['name'])
    for href in re.findall('(?:href|src)="([^"]+)"',t):
        u=urlsplit(href)
        if u.scheme:continue
        dest=root/(u.path or f.name)
        if dest.is_dir():dest=dest/'index.html'
        assert dest.is_file(),dest
        if u.fragment:assert f'id="{u.fragment}"' in dest.read_text()
assert not urls and len(titles)==11
print('11 unique pages, links, fragments, structured data and sitemap checked')
