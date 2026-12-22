"""Weekly availability check for outward links. Never send visitor data."""
from http.client import HTTPException
from collections import defaultdict, Counter
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, urldefrag
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import html, os, re, time

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = set()

    def handle_starttag(self, tag, attrs):
        url = urldefrag(dict(attrs).get('href') or '')[0]
        p = urlsplit(url)
        if tag == 'a' and p.scheme in ('http','https') and p.hostname != 'ourhopeforisabelle.com':
            self.urls.add(url)

def collect():
    sources = defaultdict(list)
    for page in sorted(Path('docs').rglob('*.html')):
        parser = Links()
        parser.feed(page.read_text())
        for url in parser.urls:
            sources[url].append(page.name)
    return sources

def classify(url, end, body):
    old, new = map(urlsplit, (url, end))
    if old.hostname == 'docs.google.com' and old.path.startswith('/forms/d/e/'):
        if new.hostname != old.hostname or b'Our Hope for Isabelle' not in body or b'Tu pregunta o mensaje' not in body or b'<form ' not in body:
            return 'Failed', 'Check signed-out access to the bilingual contact form'
        if re.search(rb'[a-z0-9._%+-]+@(?:gmail|outlook)\.com', body, re.I):
            return 'Failed', 'Review contact form privacy'
        print('Signed-out contact form verified')
    title = re.search(rb'<title[^>]*>(.*?)</title>', body, re.I | re.S)
    if title and re.search(rb'captcha|robot check|just a moment|access denied|page not found|404 error|are you human|sorry! something went wrong|amazon sign-in', title[1], re.I):
        return 'Review', 'Challenge or error page'
    if not body or (old.path.lower().endswith('.pdf') and b'%PDF-' not in body[:1024]):
        return 'Review', 'Empty or unexpected document'
    if new.scheme != 'https' or (old.path.strip('/') and not new.path.strip('/')):
        return 'Review', 'Check destination'
    if old.hostname.removeprefix('www.') != new.hostname.removeprefix('www.'):
        return 'Review', 'Domain changed'
    return 'OK', 'Redirect' if url != end else 'Reachable'

def check(url):
    for attempt in range(2):
        try:
            req = Request(url, headers={'User-Agent':'OurHopeForIsabelle-LinkCheck/1.0 (+https://ourhopeforisabelle.com/about.html)'})
            with urlopen(req, timeout=12) as r:
                end = r.geturl()
                state, reason = classify(url, end, r.read(524288 if url.startswith('https://docs.google.com/forms/') else 65536))
                return state, reason, end
        except HTTPError as e:
            code = e.code
            end = e.geturl()
            e.close()
            if code in (401,403,405,429,451):
                return 'Review', f'HTTP {code}', end
            result = ('Failed' if code in (404,410) or code >= 500 else 'Review', f'HTTP {code}', end)
        except (OSError, ValueError, EOFError, HTTPException) as e:
            result = ('Failed', type(e).__name__, url)
        if not attempt:
            time.sleep(3)
    if result[1] == 'HTTP 503' and urlsplit(url).hostname == 'www.amazon.com' and urlsplit(url).path == '/s':
        return 'Review', 'HTTP 503 on alternate Amazon search', result[2]
    return result

def per_host(items):
    for i, url in enumerate(sorted(items)):
        if i:
            time.sleep(1)
        yield url, check(url)

WATCH = 'https://www.hopefortrisomy13and18.org/home'

def main():
    sources = collect()
    if not sources:
        raise SystemExit('No external links found')
    watch = None
    if WATCH not in sources:
        watch, reason, _ = check(WATCH)
        print('Paused link:', WATCH, watch, reason)
        if watch == 'OK':
            print('::warning::Hope for Trisomy is reachable again. Verify services before restoring the link.')
    hosts = defaultdict(list)
    for url in sources:
        hosts[urlsplit(url).hostname].append(url)
    with ThreadPoolExecutor(max_workers=5) as pool:
        rows = sorted((state, url, reason, end) for group in pool.map(lambda items:list(per_host(items)), hosts.values())
                      for url, (state, reason, end) in group)
    counts = Counter(row[0] for row in rows)
    summary = [f"## {len(rows)} external links · {counts['Failed']} failed · {counts['Review']} to review · {counts['OK']} reachable",
               'Review includes sites that block automated access. Check these manually before changing a resource. A reachable page may still have changed its services.']
    if watch:
        summary.append('Paused referral (excluded from counts) · Hope for Trisomy · '+watch+' · '+reason)
    for state in ('Failed','Review','OK'):
        if not counts[state]:
            continue
        summary.append('### '+state)
        for status,url,reason,end in rows:
            if status != state:
                continue
            pages = ', '.join(sources[url])
            target = urlsplit(end)
            dest = ' → '+target.netloc+target.path if end != url else ''
            print(status,reason,url,dest,flush=True)
            summary.append(f'- {reason} · <{url}>{html.escape(dest)} · {pages}')
    report = '\n\n'.join(summary)
    if 'GITHUB_STEP_SUMMARY' in os.environ:
        with open(os.environ['GITHUB_STEP_SUMMARY'],'a') as out:
            print(report,file=out)
    if counts['Review']:
        print("::warning::Some destinations require a manual check. See run summary.")
    if counts['Failed']:
        raise SystemExit('Persistent link failures. See run summary.')

if __name__ == '__main__':
    main()
