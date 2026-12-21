"""Read public website responses with normal certificate validation. No account access."""
import json, os, subprocess, re, gzip, ssl, socket, time
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET
from pathlib import Path
host = 'ourhopeforisabelle.com'
root = 'https://' + host + '/'
report = []
errors = []
def record(line):
    report.append(line)
    print(line,flush=True)

def check(label, task):
    for attempt in range(2):
        try:
            task()
            return
        except Exception as err:
            if attempt:
                errors.append(label)
                record(f'Failed {label} · {err}')
            else:
                time.sleep(4)

def certificate(domain,origin=False):
    endpoint='6542r2gmks-cell.github.io' if origin else domain
    with socket.create_connection((endpoint,443),timeout=10) as raw:
        with ssl.create_default_context().wrap_socket(raw, server_hostname=domain) as conn:
            cert=conn.getpeercert()
            days=int((ssl.cert_time_to_seconds(cert['notAfter'])-time.time())/86400)
            record(('GitHub origin ' if origin else 'Public ')+f'{domain} · {conn.version()} · {days} days left · {cert["issuer"][-1][0][1]}')
            if days<14:
                raise ValueError('Certificate renewal due')

def read(url):
    try:
        response=urlopen(Request(url, headers={'Accept-Encoding':'gzip','User-Agent':'Isabelle-Delivery-Check/1.0 (+https://ourhopeforisabelle.com/about.html)'}),timeout=12)
    except HTTPError as e:
        with e:
            body=e.read(30000).decode(errors='ignore')
            title=re.search('<title>([^<]+)',body,re.I)
            record(f"HTTP {e.code} · {e.headers.get('cf-ray')} · {e.headers.get('cf-mitigated')} · {title[1][:110] if title else '-'}")
        raise
    with response as res:
        if res.status!=200 or res.url != root+url.split('/',3)[3]:
            raise ValueError(f'{res.status} {res.url}')
        data=res.read()
        h=res.headers
        enc=h.get('Content-Encoding','identity')
        record(f'{url} · {res.status} · {len(data)} bytes · {enc} · {h.get("Cache-Control","-")} · {h.get("CF-Cache-Status","no CF cache header")}')
        if url==root:
            record('Server '+h.get('Server','unknown')+' · CF-Ray '+str(bool(h.get('CF-Ray'))))
            record('Response headers present — '+', '.join(k for k in ['Cache-Control','Strict-Transport-Security','Content-Security-Policy','X-Content-Type-Options','Referrer-Policy','X-Frame-Options','Permissions-Policy'] if k in h))
        if h.get('CF-Ray') and url in (root, root+'worksheet.html',root+'es/', root+'es/worksheet.html'):
            required={'X-Content-Type-Options':'nosniff','Referrer-Policy':'no-referrer','X-Frame-Options':'SAMEORIGIN'}
            for key,value in required.items():
                if h.get(key)!=value:
                    raise ValueError('Unexpected header '+key)
            if "frame-ancestors 'self'" not in h.get('Content-Security-Policy','') or 'camera=()' not in h.get('Permissions-Policy',''):
                raise ValueError('Missing Cloudflare browser policies')
        return gzip.decompress(data) if enc=='gzip' else data

def page(url):
    html=read(url).decode()
    expected=0 if url.endswith('/worksheet.html') else 1
    if len(re.findall(r"""<script[^>]* src=["']https://static\.cloudflareinsights\.com/beacon\.min\.js""",html))!=expected:
        raise ValueError('Check analytics injection or challenge page')
    if '<h1>' not in html:
        raise ValueError('Missing heading')
    if url==root:
        for asset in re.findall(r'(?:src|href)="((?:style.css|tools.js)[^"]*)"',html):
            read(root+asset)
        for name in re.findall(r'(?:srcset|src)="(family\.(?:jpg|webp))"',html):
            read(root+name)
            if name.endswith('.webp'):
                read(root+name)

def discovery():
    if 'Sitemap: '+root+'sitemap.xml' not in read(root+'robots.txt').decode():
        raise ValueError('Missing sitemap reference')
    urls=[n.text for n in ET.fromstring(read(root+'sitemap.xml')).findall('.//{*}loc')]
    record(f'Sitemap · {len(urls)} URLs')
    if root not in urls or not all(u.startswith(root) for u in urls):
        raise ValueError('Unexpected sitemap host')

def guides():
    catalog=json.loads(read(root+'.well-known/api-catalog'))
    assert catalog['linkset'][0]['service-desc'][0]['href']==root+'ai/openapi.json'
    assert '/ai/guides/{id}' in json.loads(read(root+'ai/openapi.json'))['paths']
    folder=Path('docs/guide-data')
    data=json.loads(read(root+'ai/guides'))
    assert data==json.loads((folder/'catalog.json').read_text()), 'Stale directory'
    for entry in data['guides']:
        slug=entry['id']
        assert entry['markdown']==root+'ai/guides/'+slug and re.fullmatch('[a-z0-9-]+',slug)
        body=read(entry['markdown'])
        assert body==(folder/(slug+'.txt')).read_bytes(), 'Unexpected guide '+slug
        assert '[Original guide]('+entry['url']+')' in body.decode()
    record(f"AI guides · {len(data['guides'])} published copies and source links verified")

record('## Public delivery and Cloudflare checks')
for label,name,kind in [('DNS',host,'NS'),('Root',host,'A'),('www','www.'+host,'CNAME')]:
    response=subprocess.run(['dig','+time=3','+tries=1','+short',name,kind],capture_output=True,text=True)
    record(label+' · '+(' '.join(response.stdout.split()) or 'No public answer'))
for endpoint in [host,"www."+host]:
    out=subprocess.run(["curl","-sSI","--max-time","10","https://"+endpoint+"/"],capture_output=True,text=True)
    record(endpoint+" initial response "+str([line for line in out.stdout.splitlines() if line.lower().startswith(("http/","cf-ray:","location:"))]))
for domain in [host,'www.'+host]:
    check(domain,lambda:certificate(domain))
    check(domain+" origin",lambda:certificate(domain,True))
    for scheme in ['https','http']:
        url=scheme+'://'+domain+'/'
        check(url,lambda:page(url))
check('Privacy',lambda:page(root+'worksheet.html'))
check('Spanish home',lambda:page(root+'es/'))
check('Spanish worksheet',lambda:page(root+'es/worksheet.html'))
check('Discovery',discovery)
check('Worker',guides)
check('Family resources',lambda:page(root+'carrying-to-term.html'))
if 'GITHUB_STEP_SUMMARY' in os.environ:
    Path(os.environ['GITHUB_STEP_SUMMARY']).write_text('\n\n'.join(report))
if errors:
    raise SystemExit(', '.join(errors))
