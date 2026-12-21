"""Render the built guides at phone and desktop widths in headless Chrome."""
from pathlib import Path
from html import escape
import re, shutil, subprocess, tempfile

browser = shutil.which('google-chrome') or shutil.which('chromium')
assert browser, 'Install Chrome or Chromium to test responsive layouts'
docs = Path('docs')
frames = []
for path in sorted(docs.rglob('*.html')):
    if path.stem == '404':
        continue
    body = re.sub(r'<script[^>]*>.*?</script>', '', path.read_text(), flags=re.S)
    body = re.sub('<meta http-equiv="Content-Security-Policy"[^>]*>', '', body)  # CSS is inlined for the offline srcdoc test
    body = re.sub('<link rel="stylesheet"[^>]*>', lambda _: '<style>'+ (docs/'style.css').read_text()+'</style>', body)
    if path.parent.name=='es':
        body=body.replace('src="../','src="')
    for width in [320,390,1280]:
        frames.append(f'<iframe title="{path.stem}-{path.parent.name}-{width}" width="{width}" height="860" srcdoc="{escape(body)}"></iframe>')
test = '''<!doctype html><meta charset="utf-8"><output></output>''' + ''.join(frames) + '''
<script>
onload = () => {
  const errors = [];
  for (const frame of document.querySelectorAll("iframe")) {
    const d = frame.contentDocument, root = d.documentElement;
    if (root.scrollWidth > root.clientWidth + 1) errors.push(frame.title+" overflow");
    if (frame.title.startsWith("index-")) {
      const image = d.querySelector(".portrait img"), rect = image.getBoundingClientRect();
      if (!image.naturalWidth || rect.width < 60 || rect.bottom > 800) errors.push(frame.title+" missing portrait");
      const title = d.querySelector("h1").getBoundingClientRect();
      if (rect.left < title.right && rect.top < title.bottom) errors.push(frame.title+" overlap");
    }
  }
  document.querySelector("output").textContent = errors.join(", ") || "passed";
};
</script>'''
with tempfile.TemporaryDirectory() as tmp:
    for asset in ['family.jpg','cover.jpg','family.webp','cover.webp','mark.svg']:
        shutil.copy(docs/asset, tmp)
    page = Path(tmp)/'test.html'
    page.write_text(test)
    result = subprocess.run([browser,'--headless','--disable-gpu','--disable-background-networking',
        '--hide-scrollbars','--user-data-dir='+tmp+'/profile','--dump-dom',page.as_uri()],
        capture_output=True, text=True, timeout=90, check=True)
    report = re.search('<output>(.*?)</output>',result.stdout)[1]
    assert report == 'passed', report
    print(len(frames), 'layout checks passed')

# Test both language directions with dummy entries on a local-only origin.
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import threading
with tempfile.TemporaryDirectory() as tmp:
    site=Path(tmp)
    for name in ['worksheet.html','es/worksheet.html','tools.js','style.css','mark.svg']:
        (site/name).parent.mkdir(exist_ok=True)
        shutil.copy(docs/name,site/name)
    (site/'test.html').write_text('''<!doctype html><output></output>
<iframe src="worksheet.html"></iframe><iframe src="es/worksheet.html"></iframe>
<script>
onload=()=>{
 for(const frame of document.querySelectorAll('iframe')){
   const d=frame.contentDocument, lang=d.documentElement.lang;
   d.querySelectorAll("textarea").forEach((e,i)=>e.value="test"+i);
   for(let i=0;i<4;i++){
      d.querySelector(".language").click();
      if((d.documentElement.lang===lang)!==Boolean(i%2))throw Error("Language mismatch");
      if(d.querySelectorAll("button").length!==1)throw Error("Print control");
      if(d.querySelectorAll("textarea").length!==8)throw Error("Missing fields");
      d.querySelectorAll("textarea").forEach((e,j)=>{
        if(e.value!=="test"+j || e.nextElementSibling.textContent!==e.value)throw Error("Lost field");
      });
   }
 }
 document.querySelector("output").textContent="passed";
};
</script>''')
    class Local(SimpleHTTPRequestHandler):
        def __init__(self,*args,**kwargs):
            super().__init__(*args,directory=tmp,**kwargs)
        def log_message(self,*args): pass
    with ThreadingHTTPServer(('127.0.0.1',0),Local) as server:
        threading.Thread(target=server.serve_forever,daemon=True).start()
        result=subprocess.run([browser,'--headless','--disable-gpu','--disable-background-networking',
            '--user-data-dir='+tmp+'/profile2','--dump-dom',f'http://127.0.0.1:{server.server_port}/test.html'],
            capture_output=True,text=True,timeout=60,check=True)
        server.shutdown()
        assert '<output>passed</output>' in result.stdout, 'Language change test failed'
        print('Bilingual worksheet checks passed')
