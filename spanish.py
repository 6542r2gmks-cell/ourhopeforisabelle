"""Build short Spanish editions from local copy, without a translation service."""
import json,re
from html import escape
from pathlib import Path
from ministry import books
from cards import retailer,cards

groups_es=['Al recibir la noticia','Durante el embarazo','Con tu hijo','Fe y comunidad','Después de una pérdida','Nuestra familia']
fields=['El nombre de nuestro bebé y lo que queremos que sepan','Lo que nos importa durante el trabajo de parto y el nacimiento','Si nuestro bebé está estable, qué deseamos para la primera hora','Si necesita más ayuda, preguntas para el equipo','Bienestar, alimentación, abrazos, fotos, visitas u oración','Si nos separan, ¿quién recibirá las noticias y cómo?','¿Qué falta por decidir? ¿Quién dará seguimiento y cuándo?','Fecha, contacto del equipo y dónde se guarda el plan actualizado']
def block(line):
    tag={'#':'h2','>':'blockquote','-':'li'}.get(line[0],'p')
    txt=escape(line if tag=='p' else line[1:])
    return f'<{tag}>'+re.sub(r'\[([^]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',txt)+f'</{tag}>'

def current_page(html,path):
    """Keep the current label visible without making it a link to itself."""
    def label(match):
        if match[2]!=(path or './'):
            return match[0]
        return f'<span {match[1]}aria-current="page"{match[3]}>{match[4]}</span>'
    # Keep the menu stable. Footer shortcuts only fill gaps in the article.
    top,footer=html.split('<footer>',1)
    if 'href="reading.html"' in top:
        footer=footer.replace('<a href="reading.html">Recommended books</a>. ','').replace(' · <a href="reading.html">Libros</a>','')
    if 'href="about.html"' in top:
        footer=footer.replace(' <a href="about.html">About these guides &amp; their limits</a>.','')
    if 'href="contact.html"' in top:
        footer=footer.replace('<a href="contact.html">Contact us</a> · ','').replace(' · <a href="contact.html">Contacto</a>','')
    html=top+'<footer>'+footer
    return re.sub(r'<a ([^>]*?)href="([^"]+)"([^>]*)>(.*?)</a>',label,html,flags=re.S)

def publish(out,base,pages,groups,clinical,versioned,form_url):
    es=out/'es'
    es.mkdir(exist_ok=True)
    content={}
    for part in Path('spanish.txt').read_text().strip().split('@')[1:]:
        first,*lines=part.strip().splitlines()
        key,title=first.split('|')
        content[key]=(title,lines)
    assert set(content)=={'index',*pages}
    def links(keys):
        return ' · '.join(f'<a href="{k}.html">{content[k][0]}</a>' for k in keys)
    def tiles(keys):
        return '<div class="grid">'+''.join(f'<a class="tile" href="{k}.html"><span aria-hidden="true">→</span><b>{content[k][0]}</b></a>' for k in keys)+'</div>'
    for key,(title,lines) in content.items():
        file=key+'.html'
        path='' if key=='index' else file
        en=base+path
        url=base+'es/'+path
        original=(out/file).read_text()
        alt=''.join(f'<link rel="alternate" hreflang="{lang}" href="{href}">' for lang,href in [('en',en),('es',url),('x-default',en)])
        english=original.replace('</head>',alt+'</head>').replace('</nav></header>',f'<a class="language" lang="es" hreflang="es" href="es/{path}">Español</a></nav></header>')
        (out/file).write_text(current_page(english,path))
        head=original.split('<title>')[0].replace('lang="en"','lang="es"')
        desc=lines[0]
        label=escape(('El libro' if key=='book' else title)+' | Our Hope for Isabelle')
        schema={'@context':'https://schema.org','@type':'WebPage','url':url,'inLanguage':'es','name':title,'description':desc,'isBasedOn':en}
        tools=f'<script defer src="../{versioned("tools.js")}"></script>' if 'tools.js?v=' in original else ''
        analytics=original.split('</footer>')[1]
        body=''.join(map(block,lines[1:]))
        body=re.sub(r'(?:<li>[^<]*</li>)+',r'<ul>\g<0></ul>',body)
        if key=='index':
            main=f'''<section class="welcome wrap"><div class="hello"><div><p class="tag">{title}</p><h1>Dios ama a tu bebé.<br><em>Aquí hay un lugar para ti.</em></h1><p class="intro">{desc}</p><div class="actions"><a class="btn" href="resources.html">Ver las guías</a><a href="hope.html">Nuestra esperanza</a></div></div><a class="portrait" href="isabelle.html"><img fetchpriority="high" src="../family.webp" width="882" height="980" alt="Elizabeth y Taylor con Isabelle en brazos"></a></div><h2 id="guides">¿Qué necesitas hoy?</h2>{tiles('trisomy-18 birth-plan hospital home-care alongside grief'.split())}<p class="browse">{links(['carrying-to-term','expecting-together','parent-support','appointment'])}</p></section><section class="band"><div class="wrap">{body}<p>{links(['celebrating','prayer'])}</p></div></section>'''
        else:
            if key=='resources':
                body+=''.join('<section class="group"><h2>'+t+'</h2><ul>'+''.join('<li>'+links([k])+'</li>' for k in keys.split())+'</ul></section>' for t,(_,keys) in zip(groups_es,groups))
            if key=='share':
                body+=cards(True)+'<section class="screen"><h2>Para el boletín de la iglesia</h2><p>Elizabeth y Taylor Bloomquist, los padres de Isabelle, ofrecen guías cristianas gratuitas en español e inglés sobre la trisomía 18, la preparación para el parto y el duelo por la pérdida de un bebé. Visita ourhopeforisabelle.com/es/.</p></section>'
            if key=='reading':
                for title0,author,target,*_ in books:
                    if title0==books[0][0]:
                        body+='<h2>Our Hope for Isabelle</h2>'+retailer(True)
                        continue
                    dest=target if target.startswith('https:') else 'https://www.amazon.com/dp/'+target
                    body+=f'<p><a href="{escape(dest)}" lang="en">{escape(title0)}</a> · {escape(author)}</p>'
            if key=='book':
                body='<img class="cover" src="../cover.webp" alt="Portada original de Our Hope for Isabelle">'+retailer(True)+body
            if key=='contact':
                body=f'<section class="sheet">{body}<p><a class="btn" href="{form_url}">Abrir el formulario de Google</a></p><p class="fine">Google Forms guarda tu mensaje y tu correo para que podamos responderte. Puedes escribirnos en español o en inglés.</p></section>'
            if key=='worksheet':
                body+='<div class="sheet">'+''.join(f'<label>{f}<textarea rows="2" autocomplete="off" spellcheck="false"></textarea><span class="paper"></span></label>' for f in fields)+'</div>'
            if key in ('worksheet','appointment'):
                action='Imprimir o guardar en PDF' if key=='worksheet' else 'Imprimir preguntas'
                body+=f'<div class="tools" data-print="{action}"></div>'
            scope='<p class="fine scope">Escribimos como padres. Consulta al equipo médico sobre la atención de tu bebé.</p>' if key in clinical else ''
            main=f'''<article class="{key}"><h1>{title}</h1><p class="intro">{desc}</p>{scope}{body}<p class="fine screen">Versión en español de la guía familiar</p></article>'''
            other=[k for k in pages[key][4] if k not in (key,'hope','isabelle','book','resources') and f'href="{k}.html"' not in main]
            if key!='resources' and other:
                main+='<section class="band"><div class="wrap"><h2>También te puede servir</h2>'+tiles(other)+'</div></section>'
        translation=head+f'''<title>{label}</title><meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">{alt}<link rel="icon" href="../mark.svg"><link rel="stylesheet" href="../{versioned('style.css')}">
<meta name="referrer" content="no-referrer"><meta property="og:title" content="{label}"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{base}{'cover' if key=='book' else 'family'}.jpg">
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script>{tools}</head>
<body><a class="skip" href="#main">Ir al contenido</a><header><a class="brand" href="./" lang="en"><img src="../mark.svg" alt="" width="40" height="40">Our Hope for Isabelle</a><nav><a href="./#guides">Inicio</a><a href="isabelle.html">Isabelle</a><a href="hope.html">Nuestra fe</a><a href="resources.html">Recursos</a><a href="book.html">El libro</a><a class="language" href="../{path}" hreflang="en" lang="en">English</a></nav></header>
<main id="main">{main}</main>
<footer><p id="immediate-help">Apoyo emocional en EE. UU. en español. Llama al <a href="tel:988">988</a> y marca 2, envía AYUDA al <a href="sms:988">988</a> o usa el <a href="https://988lifeline.org/es/servicios-de-traduccion/servicios-en-espanol/">chat en español</a>.</p>
<p>Compartimos nuestra esperanza en Jesucristo como papás de Isabelle. <a href="about.html">Acerca de las guías y la privacidad</a> · <a href="reading.html">Libros</a></p><p>© Elizabeth y Taylor Bloomquist · <a href="contact.html">Contacto</a></p></footer>'''+analytics
        (es/file).write_text(current_page(translation,path))
    with (out/'llms.txt').open('a') as f:
        f.write('\n## Guías en español\n\n- [Inicio]('+base+'es/)\n- [Todas las guías]('+base+'es/resources.html)\n')
    # Carry existing textarea nodes across a language change, entirely on device.
    worksheets=[out/'worksheet.html',es/'worksheet.html']
    originals=[p.read_text() for p in worksheets]
    for p,source,other in zip(worksheets,originals,reversed(originals)):
        other_body=other.split('<body>')[1].split('</body>')[0]
        other_body=re.sub('<textarea[^>]*></textarea>','<span data-slot></span>',other_body)
        template='<template id="other-language" data-title="'+re.search('<title>(.*?)</title>',other)[1]+'">'+other_body+'</template>'
        p.write_text(source.replace('</body>',template+'</body>'))
