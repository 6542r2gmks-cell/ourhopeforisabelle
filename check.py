import json, re
from pathlib import Path
from xml.etree import ElementTree as ET
from urllib.parse import urlsplit
root=Path('docs')
urls=[el.text for el in ET.parse(root/'sitemap.xml').findall('.//{*}loc')]
titles=set()
for folder in (root, root/'es'):
    for name in ('reading','book'):
        page=(folder/(name+'.html')).read_text()
        assert 'rel="sponsored" href="https://www.amazon.com/dp/B0BWX67RC5?tag=fuelingcurios-20"' in page
        assert 'Our Hope for Isabelle | Our Hope for Isabelle' not in page
    assert (folder/'share.html').read_text().count('class="referral"')==6
for f in root.glob('*.html'):
    if f.name=='404.html':continue
    t=f.read_text().split('<template')[0]
    assert t.count('<h1>')==1
    assert f.stem=='about' or 'href="about.html"' in t
    expected = int(f.stem != 'worksheet' and 'rel="canonical" href="https://ourhopeforisabelle.com/' in t)
    assert t.count('data-cf-beacon=') == len(re.findall(r"""<script[^>]* src=["']https://static\.cloudflareinsights\.com/beacon\.min\.js""",t)) == expected, f
    if expected:
        assert json.loads(re.search(r"data-cf-beacon='([^']+)'",t)[1])['token']=='e23c1d9b580842d2818a5fb3c46d9584'
    assert ('data-print=' in t) == (f.stem in {'appointment','worksheet'})
    if f.stem=='celebrating': assert '<blockquote' not in t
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
assert len(titles)==33
for path in (root/'es').glob('*.html'):
    html=path.read_text()
    assert '](' not in html, path
    en=(root/path.name).read_text()
    suffix='' if path.stem=='index' else path.name
    url='https://ourhopeforisabelle.com/es/'+suffix
    urls.remove(url)
    assert '<html lang="es">' in html and html.split('<template')[0].count('<h1>')==1
    assert 'href="es/'+suffix+'">Español' in en
    assert 'href="../'+suffix+'" hreflang="en"' in html
    assert 'rel="canonical" href="'+url+'"' in html
    for document in (en,html):
        assert 'rel="alternate" hreflang="es" href="'+url+'"' in document
    for link in re.findall('(?:href|src)="([^"]+)"',html.split('<template')[0]):
        u=urlsplit(link)
        if u.scheme:continue
        dest=path.parent/(u.path or path.name)
        if dest.is_dir():dest=dest/'index.html'
        assert dest.is_file(),dest
        if u.fragment:assert f'id="{u.fragment}"' in dest.read_text()
    if path.stem=='worksheet':
        assert html.count('<textarea')==8 and 'cloudflareinsights' not in html and "connect-src 'none'" in html
assert not urls
print('66 unique pages, links, fragments, structured data and sitemap checked')
js=(root/'tools.js').read_text()
assert not re.search(r'fetch\(|XMLHttpRequest|sendBeacon|localStorage|sessionStorage',js)
assert '<form' not in (root/'worksheet.html').read_text()
assert (root/'worksheet.html').read_text().count('<textarea')==8
assert (root/'resources.html').read_text().count('class="entry"')==30
assert 'first-days.html' not in (root/'trisomy-18.html').read_text()
assert (root/'cover.jpg').read_bytes()[:2]==bytes.fromhex("ffd8")
assert (root/'CNAME').read_text().strip()=='ourhopeforisabelle.com'
shelf=(root/'reading.html').read_text()
assert shelf.count('class="volume"')==6 and shelf.count('www.amazon.com/s?k=')==5
assert shelf.count('href="https://www.amazon.com/dp/')==6 and 'store=amazon&amp;format=EBOOK' in shelf
assert 'store=amazon&amp;format=EBOOK' in (root/'book.html').read_text()
for page in root.glob('*.html'):
    if page.name!='404.html':
        assert page.stem=='hope' or 'href="hope.html"' in page.read_text()
print('Six book destinations, five fallback searches and Christian navigation checked')
for page in root.glob('*.html'):
    if page.name not in ('404.html','book.html'):
        assert not re.search(r'In Chapter|On pages? [0-9]|class="passage"|In the book,|A moment from the book',page.read_text()), page
assert (root/'isabelle.html').read_text().count('Happy Birthday')==1

home=(root/'index.html').read_text()
assert 'cover.jpg' not in home and 'family.jpg' in home
assert 'cover.jpg' in (root/'book.html').read_text()
assert 'oai_link_source' not in home
for slug in ('trisomy-18','carrying-to-term','expecting-together','birth-plan','home-care'):
    page=(root/(slug+'.html')).read_text()
    assert 'href="grief.html"' not in page and 'cover.jpg' not in page
assert 'href="mothers.html"' in (root/'grief.html').read_text()

# Delivery configuration is independent of Cloudflare proxy status.
for path in root.glob('*.html'):
    if path.stem=='404':
        continue
    markup=path.read_text()
    assert 'http-equiv="Content-Security-Policy"' in markup
    if path.stem=='worksheet':
        assert "connect-src 'none'" in markup and 'cloudflareinsights' not in markup
    if path.stem in {'resources','appointment','worksheet','what-to-say','work','alongside'}:
        assert 'tools.js?v=' in markup
    for asset in re.findall(r'srcset="([^"]+)"',markup):
        webp=root/asset
        assert webp.read_bytes()[8:12]==b'WEBP'
        assert webp.stat().st_size < webp.with_suffix('.jpg').stat().st_size
print('Verified local assets, browser policy and worksheet isolation')
folder=root/'guide-data'
entries=json.loads((folder/'catalog.json').read_text())['guides']
assert sorted(e['url'] for e in entries)==sorted(el.text for el in ET.parse(root/'sitemap.xml').findall('.//{*}loc') if '/es/' not in el.text)
assert sorted(e['id'] for e in entries)==sorted(f.stem for f in folder.glob('*.txt'))
for e in entries:
    body=(folder/(e['id']+'.txt')).read_text()
    assert '[Original guide]('+e['url']+')' in body and '# ' in body
    assert not re.search(r'<(script|textarea|input|form)\b',body,re.I)
    assert e['markdown'] in (root/(e['id']+'.html')).read_text()
print('Verified guide exports and source links')

# Compare resolved links, excluding the inactive alternate worksheet template.
# Allow jumps to sections and the persistent header's shortcuts to the directory.
from urllib.parse import urljoin
from collections import Counter
def anchors(markup,current):
    return [urljoin(current,href).replace('/index.html','/') for href in re.findall(r'<a\b[^>]*\bhref="([^"]*)"',markup)]
for f in root.rglob('*.html'):
    if f.stem=='404':continue
    current='https://ourhopeforisabelle.com/'+str(f.relative_to(root)).replace('index.html','')
    html=f.read_text().split('<template')[0]
    assert current not in anchors(html,current), f
    for start,end in [('header','header'),('main','footer')]:
        region=html.split('<'+start,1)[1].split('</'+end+'>',1)[0]
        duplicates=[u for u,n in Counter(anchors(region,current)).items() if n>1]
        assert not duplicates,(f,duplicates)
    assert '<spanaria-' not in html and '<spanclass' not in html
print('Both languages checked for self-links and repeated navigation or content destinations')

# Check both editions against the same visitor-facing commitments.
for edition in (root,root/'es'):
    home=(edition/'index.html').read_text().split('<main')[1].split('</main>')[0]
    assert 'family.webp' in home and 'cover.' not in home, edition
    for topic in ('trisomy-18','birth-plan','hospital','home-care','alongside','grief'):
        assert f'href="{topic}.html"' in home, (edition,topic)
    for slug in ('trisomy-18','carrying-to-term','expecting-together','birth-plan','home-care'):
        main=(edition/(slug+'.html')).read_text().split('<main')[1].split('</main>')[0]
        assert not re.search(r'href="(?:grief|first-days)\.html|cover\.(?:jpg|webp)',main),slug
    for path in edition.glob('*.html'):
        if path.stem=='404':
            continue
        text=path.read_text()
        visible=text.split('<template')[0]
        assert ('data-print=' in visible)==(path.stem in {'appointment','worksheet'}),path
        if path.stem=='worksheet':
            assert '<form' not in text.lower() and "connect-src 'none'" in text,path
            assert 'cloudflareinsights' not in text and 'data-cf-beacon' not in text,path
            scripts=re.findall(r'<script\b[^>]*>',text,re.I)
            active=[tag for tag in scripts if 'type="application/ld+json"' not in tag]
            assert len(active)==1 and re.fullmatch(r'<script defer src="(?:\.\./)?tools\.js\?v=[a-f0-9]+">',active[0]),path
        else:
            assert text.count('data-cf-beacon=')==1,path
print('Family entry points, privacy and print controls checked')

# Check the submitted snapshot without overwriting any local files.
import os, shutil, subprocess, sys, tempfile
with tempfile.TemporaryDirectory() as tmp:
    clean=Path(tmp)
    generated=clean/'docs'
    generated.mkdir()
    for source in ('build.py','cards.py','spanish.py','spanish.txt','companion.py','discovery.py','ministry.py'):
        shutil.copy(source,clean)
    for asset in ('style.css','tools.js'):
        shutil.copy(root/asset,generated)
    env=os.environ.copy()
    env.pop('SITE_URL',None)
    subprocess.run([sys.executable,'build.py'],cwd=clean,env=env,check=True)
    expected={p.relative_to(generated) for p in generated.rglob('*') if p.is_file()} - {Path('style.css'),Path('tools.js')}
    actual={p.relative_to(root) for pattern in ('**/*.html','guide-data/*','sitemap.xml','robots.txt','llms.txt')
            for p in root.glob(pattern) if p.is_file()}
    changed=[str(p) for p in sorted(expected&actual) if (generated/p).read_bytes()!=(root/p).read_bytes()]
    assert expected==actual and not changed, ('Source and published files differ. Run python3 build.py and review stale files.',sorted(expected^actual),changed)
print('Clean rebuild matches',len(expected),'published files')

for edition in (root,root/'es'):
    card=(edition/'contact.html').read_text()
    assert 'mailto:' not in card and '<iframe' not in card and '<form' not in card
    assert len(re.findall(r'href="https://docs.google.com/forms/d/e/[A-Za-z0-9_-]{20,}/viewform"',card))==1, 'Set a verified public responder link before publishing'
    for page in ('index','resources','book'):
        assert (edition/(page+'.html')).read_text().count('href="contact.html"')==1
