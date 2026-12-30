"""Send only changes to public sitemap entries once GitHub Pages serves them."""
import json, os, re, subprocess, time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from xml.etree import ElementTree as ET

HOST = 'ourhopeforisabelle.com'
ROOT = 'https://' + HOST + '/'
DOCS = Path('docs')

def urls(xml):
    found = {}
    for node in ET.fromstring(xml).findall('.//{*}loc'):
        url = node.text
        if not url.startswith(ROOT) or not re.fullmatch(r'(?:es/)?(?:[a-z0-9-]+\.html)?', url[len(ROOT):]):
            raise ValueError('Unexpected sitemap URL')
        found[url] = url[len(ROOT):] + ('index.html' if url.endswith('/') else '')
    return found

def changed(old, current, paths):
    return sorted((old.keys() ^ current.keys()) |
                  {url for url, name in current.items() if 'docs/' + name in paths})

# Cloudflare Search for Agents inserts this exact block at the canonical link.
# Accept at most one block, only in HTML. No other delivery differences pass.
EDGE_SEARCH = b'<meta name="agent:instructions" content="Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown."><meta name="agent:endpoint" content="https://ourhopeforisabelle.com/.well-known/search?q={query}"><meta name="agent:method" content="GET"><meta name="agent:documentation" content="https://developers.cloudflare.com/ai-search/how-to/search-for-agents/">'

def matches_delivery(actual, expected):
    if actual == expected:
        return True
    if not expected.startswith(b'<!doctype html>') or actual.count(EDGE_SEARCH) != 1:
        return False
    return actual.replace(EDGE_SEARCH, b'', 1) == expected

def published(url, expected):
    try:
        with urlopen(Request(url, headers={'Cache-Control':'no-cache','User-Agent':'Isabelle-Publication-Check/1.0 (+https://ourhopeforisabelle.com/about.html)'}), timeout=12) as response:
            if expected is None:
                return response.url != url
            return response.url == url and response.status == 200 and matches_delivery(response.read(), expected)
    except HTTPError as err:
        return expected is None and err.code in (404, 410)
    except (URLError, TimeoutError):
        return False

def main():
    before = os.environ.get('BEFORE') or 'HEAD^'
    if before != 'HEAD^' and not re.fullmatch('[a-f0-9]{40}', before):
        raise ValueError('Use a full commit SHA')
    old = urls(subprocess.check_output(['git','show',before+':docs/sitemap.xml']))
    current = urls((DOCS/'sitemap.xml').read_bytes())
    paths = subprocess.check_output(['git','diff','--name-only',before,'HEAD','--','docs']).decode().splitlines()
    # Recheck the latest content release when only the publication checker changes.
    if not paths and os.environ.get('GITHUB_EVENT_NAME') == 'push':
        release = subprocess.check_output(['git','log','--first-parent','-1','--format=%H','--','docs']).decode().strip()
        parent = release + '^'
        old = urls(subprocess.check_output(['git','show',parent+':docs/sitemap.xml']))
        paths = subprocess.check_output(['git','diff','--name-only',parent,release,'--','docs']).decode().splitlines()
    changes = changed(old,current,paths)
    if not changes:
        print('No changed pages')
        return
    keyfile, = [p for p in DOCS.glob('*.txt') if re.fullmatch('[0-9a-f]{32}',p.stem)]
    key = keyfile.stem
    if keyfile.read_text().strip() != key:
        raise ValueError('Invalid IndexNow key file')
    pending = {url:(DOCS/current[url]).read_bytes() if url in current else None for url in changes}
    pending[ROOT+keyfile.name] = keyfile.read_bytes()
    deadline = time.monotonic()+720
    while pending:
        for url in list(pending):
            if published(url,pending[url]):
                del pending[url]
        if pending:
            if time.monotonic() >= deadline:
                raise RuntimeError(f'Pages publication unconfirmed for {len(pending)} files. Retry after deployment.')
            print('Waiting for Pages:', len(pending), flush=True)
            time.sleep(20)
    payload = json.dumps({'host':HOST,'key':key,'urlList':changes}).encode()
    req = Request('https://api.indexnow.org/indexnow',data=payload,headers={'Content-Type':'application/json; charset=utf-8'})
    with urlopen(req,timeout=30) as res:
        if res.status not in (200,202):
            raise RuntimeError(res.status)
        print('IndexNow received',len(changes),'URLs, HTTP',res.status,
              '(key verification pending)' if res.status == 202 else '')
        print(*changes,sep='\n')

if __name__ == '__main__':
    main()
