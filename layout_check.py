"""Render the built guides at phone and desktop widths in headless Chrome."""
from pathlib import Path
from html import escape
import re, shutil, subprocess, tempfile

browser = shutil.which('google-chrome') or shutil.which('chromium')
assert browser, 'Install Chrome or Chromium to test responsive layouts'
docs = Path('docs')
frames = []
for path in sorted(docs.glob('*.html')):
    if path.stem == '404':
        continue
    body = re.sub(r'<script[^>]*>.*?</script>', '', path.read_text(), flags=re.S)
    body = re.sub('<meta http-equiv="Content-Security-Policy"[^>]*>', '', body)  # CSS is inlined for the offline srcdoc test
    body = re.sub('<link rel="stylesheet"[^>]*>', lambda _: '<style>'+ (docs/'style.css').read_text()+'</style>', body)
    for width in [320,390,1280]:
        frames.append(f'<iframe title="{path.stem}-{width}" width="{width}" height="860" srcdoc="{escape(body)}"></iframe>')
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
