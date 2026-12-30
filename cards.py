from ministry import paperback
from html import escape

def retailer(es=False):
    notice = ('El libro está en inglés. Podemos recibir regalías y, como afiliados de Amazon, una comisión por compras que cumplan los requisitos.' if es else
              'We wrote this book and may receive royalties. As an Amazon Associate I earn from qualifying purchases.')
    label = 'Ver el libro en Amazon' if es else 'View the book on Amazon'
    kindle = 'Kindle en Books2Read' if es else 'Kindle via Books2Read'
    return f'<p class="fine">{notice}</p><div class="retail"><a class="btn" rel="sponsored" href="{escape(paperback)}">{label}</a><a href="https://books2read.com/u/3R0DDR?store=amazon&amp;format=EBOOK">{kindle}</a></div>'

def cards(es=False):
    topics=[
    ('trisomy-18','When you first hear “trisomy 18”','Al escuchar «trisomía 18»','Questions to take to your next appointment.','Preguntas para la próxima consulta.'),
    ('birth-plan','Preparing to meet your baby','Prepararse para conocer a su bebé','Talk through what matters to your family before delivery.','Conversen sobre lo que más les importa antes del parto.'),
    ('fathers','For a dad who is grieving','Para un papá en duelo','Taylor writes about going back to work and worrying about Elizabeth.','Taylor cuenta cómo fue volver al trabajo mientras se preocupaba por Elizabeth.'),
    ('what-to-say','When a friend loses a baby','Cuando un amigo pierde a su bebé','What to say, what to bring and how to keep showing up.','Qué decir, qué llevar y cómo seguir acompañando a la familia.'),
    ('alongside','For churches and pastors','Para iglesias y pastores','Ways your church can care for a family during pregnancy.','Cómo acompañar a la familia durante el embarazo.'),
    ('first-days','After losing your baby','Tras la pérdida de tu bebé','A place to start in the first few days.','Por dónde empezar en los primeros días.')]
    html='<div class="referrals">'
    for key,en,sp,detail,info in topics:
        route=('es/' if es else '')+key+'.html'
        image=('../' if es else '')+'cards/'+route.replace('/','-')+'.svg'
        html+=f'<a class="referral" href="{key}.html"><img width="112" height="112" src="{image}" alt=""><span><small>Our Hope for Isabelle</small><strong>{sp if es else en}</strong>{info if es else detail}<small>ourhopeforisabelle.com/{route}</small></span></a>'
    return html+'</div>'
