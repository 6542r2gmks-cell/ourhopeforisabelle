"""Create alternate representations from the same published text as the HTML."""
from html.parser import HTMLParser
from urllib.parse import urljoin
import json, re

class Guide(HTMLParser):
    def __init__(self, url):
        super().__init__()
        self.url=url
        self.parts=[]
        self.link=''
        self.skip=0

    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag in ('script','style','textarea','nav'):
            self.skip+=1
        if self.skip:
            return
        if tag in ('h1','h2','h3'):
            self.parts.append('\n\n'+'#'*int(tag[1])+' ')
        elif tag=='li':
            self.parts.append('\n- ')
        elif tag=='a' and a.get('href'):
            self.link=urljoin(self.url,a['href'])
            self.parts.append('['+('Meet Isabelle' if a.get('class')=='portrait' else ''))
        elif tag in ('br','label','summary','p','div','blockquote','section'):
            self.parts.append('\n\n')
        if tag=='blockquote':
            self.parts.append('> ')

    def handle_endtag(self,tag):
        if tag in ('script','style','textarea','nav'):
            self.skip-=1
        elif not self.skip:
            if tag=='a' and self.link:
                self.parts.append(']('+self.link+') ')
                self.link=''
            if tag in ('h1','h2','h3','p','ul','summary','blockquote','label'):
                self.parts.append('\n\n')
            if tag in ('b','span','small'):
                self.parts.append(' ')

    def handle_data(self,text):
        if not self.skip:
            self.parts.append(re.sub(r'\s+',' ',text))

    def markdown(self):
        return re.sub(r'\n[ \n]*\n','\n\n',''.join(self.parts)).strip()

def export(out,base,pages,groups):
    (out/"guide-data").mkdir(exist_ok=True)
    topics={s:t for t,keys in groups for s in keys.split()}
    entries=[]
    for slug in ['index',*pages]:
        url=base+('' if slug=='index' else slug+'.html')
        source=(out/(slug+'.html')).read_text()
        title,desc=('Christian support for families facing trisomy 18','Start with your family’s questions.') if slug=='index' else pages[slug][1:3]
        main=source.split('<main id="main">')[1].split('</main>')[0]
        if slug!='index':
            main=main[main.index('<h1>'):].split('</article>')[0].split('<p class="fine screen">')[0]
        parser=Guide(url)
        parser.feed(main)
        md=parser.markdown()
        if slug in ('contact','resources','book'):
            md='\n'.join(line.rstrip() for line in md.splitlines())
        md=re.sub(r'\) \[',')\n\n[',md).replace('Words you could use ', 'Words you could use — ').replace('A prayer for today ', 'A prayer for today — ')
        entries.append(dict(id=slug,title=title,summary=desc,topic=topics.get(slug,'Start here'),url=url,markdown=base+'ai/guides/'+slug))
        (out/'guide-data'/(slug+'.txt')).write_text(md+'\n\n[Original guide]('+url+') · [About our family resources]('+base+'about.html)\n')
    (out/'guide-data'/'catalog.json').write_text(json.dumps({'site':'Our Hope for Isabelle','scope':'Christian support from Isabelle’s parents. General information only.','guides':entries},ensure_ascii=False,indent=2)+'\n')
