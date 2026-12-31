"""Regenerate the static guides with Python 3. No third-party packages."""
from pathlib import Path
from html import escape
import json, os, hashlib
out=Path('docs')
base=os.getenv('SITE_URL','https://ourhopeforisabelle.com').rstrip('/')+'/'
name='Our Hope for Isabelle'
pages={}
def guide(slug,label,h,desc,body,related):
    pages[slug]=(label,h,desc,body,related.split())
guide('first-days','Our baby passed away','The first days after losing your baby','If you can only manage one thing today, ask someone you trust to stay with you or handle the next phone call.','''
<h2>If you’re still at the hospital</h2>
<p>Ask your nurse who can sit down with you before you leave. A social worker, chaplain or bereavement coordinator may be able to walk through the decisions with you. You can ask them to write down what needs an answer today and what can wait.</p>
<blockquote>Could you put the next steps on one sheet of paper, with the name and number of the person we can call tomorrow?</blockquote>
<p>If you’d like time with your baby, ask what is possible. Some families want a photograph, a handprint or a blanket. If you’re unsure, ask whether someone can keep those things for you. If you have no keepsakes, you still have every right to remember your baby.</p>
<h2>Before going home</h2>
<p>Ask the care team for written instructions about physical recovery, follow-up visits, warning signs and whom to call after hours. Ask about feeding or milk supply if that’s on your mind. Your own care still matters.</p>
<h2>Let one person tell the others</h2>
<blockquote>Our baby passed away. We’re heartbroken. Would you let the family know and ask them to give us some quiet tonight? Please don’t post anything online.</blockquote>
<p>If a friend is going to your home, tell them what to leave just as it is. You get to decide when to move the car seat, clothes or anything else.</p>
''','support remembering couples')
guide('fathers','I’m a dad','Grieving as a father after losing a baby','People may ask how your partner is doing and forget to ask about you. You’re a parent who lost a baby, too.','''
<p>Expecting a baby? <a href="expecting-together.html">Read Taylor’s reflections for dads during pregnancy.</a></p>
<h2 id="heartbeat">My tattoo of Isabelle’s heartbeat</h2>
<p class="tag">From Taylor, Isabelle’s dad</p>
<p>I got a soundwave tattoo of Isabelle’s heartbeat. When I scan it with the <a href="https://www.skinmotion.com/product">Skin Motion</a> app, I can hear my daughter’s heart beating again.</p>
<p>When I think about going to ultrasounds with Elizabeth, I remember seeing that little flutter on the screen and hearing it for the first time. That was time the three of us spent together.</p>
<p>If you’d like to tell someone about your baby, you might start with a sound, a picture or a moment you remember. You don’t need a recording to share what that day meant to you.</p>
<h2>When everyone calls you for updates</h2>
<p>You might be the one returning calls, talking to the hospital or making arrangements. Handing off one job can give you a little time to be with your family.</p>
<blockquote>Can you take the calls tonight? I want to be with my wife, and I’m having a hard time getting through the story again.</blockquote>
<h2>When a coworker asks about your wife</h2>
<p class="tag">From Taylor, Isabelle’s dad</p>
<p>I appreciated people asking how Elizabeth was doing. I was worried about her, too. It was frustrating at times when that was the extent of the conversation. What I eventually realized was that I could answer their question and share a little of what I was working through as well.</p>
<blockquote>I appreciate you asking about her. I’m back at work, but it’s still challenging to balance everything. I worry about her when I’m here.</blockquote>
<p>If that’s all you want to say, you can leave it there. When you get home, tell your wife who asked about her. She may have spent the entire day at home without hearing from any of those people.</p>
<p><a href="work.html#first-week">What helped me when I went back to work and Elizabeth was still at home</a></p>
<h2>Something we could do together</h2>
<p>Elizabeth got involved with Hope Mommies. I helped put together Hope Boxes, met other parents and got to watch my wife’s ministry grow. I thought I was supporting Elizabeth. I benefited from it as well.</p>
<p><a href="https://postpartum.net/group/dads-in-loss-support-group/">Dads in Loss at Postpartum Support International</a> offers a free virtual peer group for fathers after pregnancy or infant loss. Check the group page for the next meeting and registration.</p>
<h2>If you’re a friend or coworker</h2>
<p>After you ask how his family is doing, give him time to answer a second question. “How are you doing?” If he usually spends lunch checking in at home, ask what would help before making plans.</p>
<blockquote>I’m picking up lunch today. Can I bring you something so you have a little more time to call home?</blockquote>
''','couples support')
guide('couples','We grieve differently','How can we grieve together when we grieve differently?','One of you may want to talk about your baby at bedtime. The other may have spent all day trying to get through that conversation. Start by asking what each of you can manage tonight.','''
<h2>What helped us understand each other</h2>
<p>When Elizabeth came home from volunteering at a pregnancy resource center, Taylor tried to listen first. Some days she wanted to tell him how she had seen God use Isabelle’s life. Other days the work had been hard and she needed comfort. The same question could open either conversation. “What was it like for you today?”</p>
<h2>Try a five-minute check-in</h2>
<p>Take turns answering one question. Let the other person finish. You can pass on any question, or write your answer if saying it is hard.</p>
<ul><li>When did you miss our baby most today?</li><li>Is there something you’d like me to remember with you?</li><li>Would you like me to listen, help with something, pray with you or sit close?</li></ul>
<h2>When you hear silence as distance</h2>
<blockquote>When I bring up our baby and we change the subject, I feel alone. Is there a time tomorrow when I could tell you what I’ve been thinking about?</blockquote>
<p>It’s okay to need a pause. Give your spouse a time to come back to the conversation, and be the one to bring it up again.</p>
<blockquote>I want to hear this. I’m worn out tonight. Can we sit on the porch after breakfast and talk then?</blockquote>
<h2>Make a plan for the next invitation</h2>
<p>Before a baby shower, church service or family gathering, decide together whether to go, whether one of you might go alone, and how to leave early. A hand squeeze can mean “I’m ready.” If conversations keep leaving one of you alone in your grief, consider a counselor familiar with pregnancy and infant loss.</p>
''','fathers faith remembering')
guide('what-to-say','Someone I love is grieving','What to say when someone loses a baby','A short message is enough. Acknowledge the loss, use the baby’s name if the family welcomes it, and take away the pressure to reply.','''
<h2>A text you can send today</h2>
<blockquote>I’m so sorry your baby passed away. I love you. I’m here to listen whenever you want to talk. No need to answer this.</blockquote>
<h2>What to write in a sympathy card</h2>
<p>If you remember something about their baby, write it down. It may be a detail they never knew you noticed.</p>
<blockquote>I still remember the smile on your face when you told me you’d picked out a name. I’m so glad you told me about your baby. I love you both.</blockquote>
<p>If you never got to meet their baby, you can say that too.</p>
<blockquote>I wish I’d had the chance to hold your little one. I’m so sorry. I’ll be thinking of you in the weeks ahead.</blockquote>
<h2>If you can offer practical help</h2>
<blockquote>Could I leave dinner on your porch Tuesday around six? I’ll text when I leave so you don’t have to come to the door.</blockquote>
<p>Wait for a yes before visiting. Check with the family before sharing their news, starting a meal calendar or posting a photo. Reach out to each parent separately, including the parent who seems to have everything under control.</p>
<h2>When you’re tempted to explain</h2>
<p>Leave out sentences that start with “at least.” Promises about another pregnancy or an explanation of God’s plan can make a parent feel their baby has been overlooked. If you share their faith, try asking whether they’d like you to pray with them.</p>
<h2>A month from now</h2>
<blockquote>I was thinking about your baby on my drive home. Would you like company for a walk this weekend?</blockquote>
<p>Put a quiet reminder on your calendar for the due date or birthday if the parents have shared it. A simple “I remember” can still matter years later.</p>
''','remembering fathers faith')
guide('faith','I’m looking for words to pray','Christian prayers after the loss of a baby','If you can’t get through a prayer today, let us pray for you. You can stop after the first few lines or ask someone you love to read them aloud.','''
<h2>A prayer of praise and lament</h2>
<blockquote class="from-us">Father, you have children who have lost one of their own, a creation masterfully crafted by You, and they are hurting. We know you know our hearts. We know you hold every tear and every thought. Lord, we ask for help. We ask for refuge for these grieving souls.</blockquote>
<blockquote class="from-us">We know you have prepared a wonderful place for their babies, who are happy and whole with You. We thank you for providing a way for our babies to spend eternity with you. We are forever grateful for your redemption in Christ Jesus. We are thankful for the atoning work on the cross for our sins. You are so gracious. Thank you for the work of salvation.</blockquote>
<blockquote class="from-us">God, we ask for your peace that surpasses all understanding to guard their hearts and encourage them as they walk this path of grief. We invite you to give them guidance and wisdom. We ask you speak to their hearts and stir within them a desire to be near you and desire you, in Jesus' name.</blockquote>
<p class="fine"><cite>Our Hope for Isabelle</cite>, “New Lives,” p. 18</p>
<h2>When you miss the little things</h2>
<p>We remember Isabelle’s long legs and the tiny nails on her fingers. What do you wish someone would ask you about your baby? If you’d like, tell someone that one thing today.</p>
<blockquote class="from-us">My prayer for you is to find peace with your journey. I pray you acknowledge the heartache and the hardship of loss and look for the light of the Lord and his footsteps carrying you. I pray when you reflect on your journey, the joy of their lives well up inside you, and the bitterness of their loss remains at bay. I pray you can feel the beauty of a soul you love in the arms of the Father, whole and wonderfully alive.</blockquote>
<p class="fine"><cite>Our Hope for Isabelle</cite>, “In the Valley,” p. 41, excerpt</p>
<h2>When the only words you have are questions</h2>
<p>In Psalm 6, David asks how long and describes a bed soaked with tears. By the end of that same prayer he is sure the Lord has heard his weeping. If all you can say today is “How long?” you can start there.</p>
<p>If you’re sitting with a grieving parent, ask before reading aloud. Use their baby’s name if they’d like you to. Stay with them when the prayer ends.</p>
''','couples what-to-say support')
guide('work','I’m going back to work','Returning to work after pregnancy or infant loss','That first week back can be the hardest. You may have made arrangements for everything at work and still wonder how things are going at home.','''
<h2 id="first-week">When your wife is still at home</h2>
<p class="tag">From Taylor, Isabelle’s dad</p>
<p>I had been given several weeks off work after Isabelle passed away. I had spent so much of that time with Elizabeth that I hadn’t anticipated how much I would worry about her when I went back to work.</p>
<p>There were days I’d come home for lunch and find Elizabeth crying on the couch. Thirty minutes later I had to turn around and go back to work. I felt guilty leaving her there.</p>
<p>My suggestion is to have two conversations before you go back. First, ask your wife what she would like you to do. Would she like you to come home for lunch, call her or see if a friend could swing by the house? Ask her who she’d be comfortable having over.</p>
<p>Then talk to your boss about what you can work out that first week.</p>
<blockquote>My wife’s still at home, and I’m concerned about her. Can we work out a time for me to check in with her over lunch this week?</blockquote>
<p>If you can’t get away and she’d like company, call that friend yourself and work out a time. Being able to call on family and friends didn’t take away the guilt I felt leaving. It helped to know Elizabeth had someone there with her.</p>
<p class="fine">More of Taylor’s experience in <cite>Our Hope for Isabelle</cite>, pp. 63 and 73–74.</p>
<h2>Before your first day back</h2>
<blockquote>Would you let the team know our baby passed away? Please thank them for their kindness. Please keep the medical details private. I’d prefer people to say hello as usual and let me bring it up.</blockquote>
<p>If you’d prefer no announcement, say that instead. Ask your manager or HR contact about available leave, flexibility, private space or employee counseling. You can ask for a written summary and decide what to pursue later.</p>
<h2>An email to your coworkers</h2>
<p>If you’d rather tell them yourself, you could send this before you go back.</p>
<blockquote>Hi everyone, I’ll be back on Monday. Our baby passed away, and I appreciate the calls and messages you’ve sent our family. I may have a hard time talking about it at work. Please come say hello and let me bring up the rest when I’m ready.</blockquote>
<p>If you’d like to keep the news private, a note to your supervisor can be enough.</p>
<blockquote>I’ll be back on Monday. Please keep what I’ve shared between us. Could we sit down for a few minutes that morning to go over the week?</blockquote>
<h2>When someone asks about the baby</h2>
<blockquote>Thank you for asking. Our baby passed away. I can’t talk about it here, but I’m grateful you remembered.</blockquote>
<p>Some days a short answer was enough. On others, Taylor found it helpful to let a coworker know how he was doing and thank them for taking the time to ask.</p>
<h2>Plan a check-in</h2>
<p>Pick a person you can text if a conversation catches you off guard. Agree on a time to revisit your workload with your supervisor. If you feel unable to do a task safely, pause and ask for help or coverage.</p>
''','fathers couples support')
guide('remembering','I want to remember my baby','Remembering your baby on birthdays, due dates and ordinary days','You can say your baby’s name, keep a memory private, or change your plans halfway through the day. You don’t owe anyone a ceremony.','''
<h2>When someone asks how many children you have</h2>
<p>There’s no single answer you have to give a stranger. You might include your baby by name, or keep the answer short when you need privacy.</p>
<blockquote>Our firstborn was a little girl. We only had a short time with her, and I like to count her, too.</blockquote>
<p>For a family list or holiday card, you can tell relatives exactly how you’d like your baby remembered.</p>
<blockquote>It means a lot to us when you include our baby among your grandchildren. Would you put their name on an ornament this year?</blockquote>
<h2>What do you remember that I might have missed?</h2>
<p>Elizabeth took a video of our family singing “Happy Birthday” to Isabelle. Taylor can still listen to <a href="fathers.html#heartbeat">Isabelle’s heartbeat through his tattoo</a>. We each have our own way of remembering our daughter.</p>
<p>One question you might ask someone who was there is, “What do you remember about that day?” You may hear a detail you never knew. If you’d like, write it down in their words.</p>
<h2>A small way to mark a date</h2>
<p>Choose a song, make breakfast together or go back to a place you visited during pregnancy. Invite someone to share one memory. If you don’t have a photograph, you could write down the first thing you imagined doing together.</p>
<h2>When the day arrives</h2>
<p>Give yourself permission to change plans. You can ask a friend to check in the day after, when the messages have slowed down.</p>
''','what-to-say faith couples')
guide('support','Find support','Pregnancy and infant loss support groups','These organizations offer different ways to connect. Choose the one that fits your family, and check its current meeting times and privacy terms before joining.','''
<h2>For parents and families</h2>
<p><a href="https://nationalshare.org/online-support">Share Pregnancy &amp; Infant Loss Support</a> has online meetings and chat options. You can start by reading the descriptions to see which group feels right.</p>
<h2>For fathers</h2>
<p><a href="https://postpartum.net/group/dads-in-loss-support-group/">Dads in Loss</a> is a free virtual peer group through Postpartum Support International for fathers grieving a pregnancy or infant loss.</p>
<h2>For mothers looking for Christian community</h2>
<p><a href="https://hopemommies.org/online-community">Hope Mommies</a> offers a private Facebook community for bereaved mothers. Check the group description before sharing anything personal.</p>
<h2>For families facing trisomy 18</h2>
<p><a href="https://trisomy.org/">Support Organization for Trisomy (SOFT)</a> offers family resources. You can also print our <a href="appointment.html">appointment questions</a>.</p>
<h2>If you’re considering remembrance photos</h2>
<p><a href="https://www.nowilaymedowntosleep.org/families/considering-our-services/">Now I Lay Me Down to Sleep</a> explains remembrance photography. Ask your hospital about availability if time is short. The linked site includes photographs of babies.</p>
<h2>For individual support</h2>
<p>Ask your hospital social worker or clinician to connect you with a licensed counselor experienced in pregnancy and infant loss. You can ask about fees, faith preferences and whether you can come together or on your own.</p>
''','first-days fathers couples')
guide('book','The book','Our Hope for Isabelle','Grieving with Joy and Hope for Eternity through Infant Loss','''
<p>By Elizabeth Bloomquist and Taylor Bloomquist</p>
<img class="cover" src="cover.jpg" width="882" height="1406" alt="Our Hope For Isabelle, by Elizabeth Bloomquist and Taylor Bloomquist"><h2>Why we wrote together</h2>
<p>Isabelle is our firstborn. We read to her and took her to the beach while we were expecting her. When she arrived, her aunt brought sprinkle cupcakes to the hospital and we sang happy birthday. <a href="isabelle.html">Meet our daughter</a>.</p>
<p>A few years after we said goodbye to Isabelle, we were talking one night about how hard it had been to find something we could read together. Elizabeth had found books that spoke to her as a mother. Where were the words for Taylor as a dad? We decided to write about the same days from both sides of our marriage.</p>
<blockquote>“We simply wanted a book for both parents to read together and unite them in their new journey in grief.”</blockquote>
<p class="fine">From the introduction to <cite>Our Hope for Isabelle</cite>, page 2</p>
<h2>Reading together</h2>
<p>The first two chapters describe our pregnancy, our time in the hospital and how we said goodbye to Isabelle. If those details feel too close today, start with Chapter Five, <cite>Finding Comfort and Support</cite>. Ask each other which kind of help you’d welcome this week. Chapter Six, <cite>Walking in Faith</cite>, explores the Christian hope behind the title.</p>
<h2>Find a copy</h2>
<p>Wood and Iron Publishing · March 2023 · Paperback<br>ISBN 9798215334867</p>
<p><a href="https://stevensbooks.com/products/our-hope-for-isabelle-grieving-with-joy-and-hope-f-9798215334867">View the paperback at Stevens Books</a> or give the ISBN to a local bookseller or librarian.</p>
<p>All the guides here are free to use without buying the book.</p>
''','couples faith support')
from companion import expand
expand(pages,guide)
from ministry import add_ministry, amazon, books
add_ministry(pages,guide)
label,h,d,b,r=pages['book']
pages['book']=(label,h,d,b.replace('<h2>Find a copy</h2>', '<h2>Find a copy</h2>'+amazon(0)),r)
form_url='https://docs.google.com/forms/d/e/1FAIpQLSfshl8fi3d23U0mYLz0Wu3d--pkXYowF1bSzNIZHntlelB9fg/viewform'
guide('contact','Contact us','Questions and bulk orders','We’re Elizabeth and Taylor, Isabelle’s parents. If you have a question about the book or one of our guides, we’d love to hear from you.',f'''
<section class="sheet">
<h2>Write to us</h2>
<p>If you’d like copies of <cite>Our Hope for Isabelle</cite> for your church, hospital or support group, let us know about how many you have in mind and when you’d like them. An estimate is fine.</p>
<p>Please leave out medical details, names of patients and payment information. This form is for inquiries only. We don’t monitor it for urgent messages.</p>
<p><a class="btn" href="{form_url}">Open our Google Form</a></p>
<p class="fine">Google Forms stores your message and reply email so we can respond. You can write in English or Spanish.</p></section>
''','')
from cards import cards as referral_cards
guide('share','Share a guide','A guide to give a family','If you’re wondering what to send a friend, pick the guide that fits today. You can share just that link.', '''
<p class="screen">Tap a card to open the guide. To hand out cards, print this page on letter paper and cut along the borders. Choose Español above for cards in Spanish.</p>
'''+referral_cards()+'''<section class="screen"><h2>For a church bulletin or resource list</h2><p>Elizabeth and Taylor Bloomquist, Isabelle’s parents, share free Christian guides in English and Spanish for families facing a trisomy 18 diagnosis, planning for birth or grieving the loss of a baby. Visit ourhopeforisabelle.com.</p></section>''','contact')
groups=[
('Hearing the news','trisomy-18 appointment research'),
('During pregnancy','carrying-to-term celebrating birth-plan worksheet'),
('With your child','hospital home-care parent-support'),
('Christian faith and community','hope prayer alongside expecting-together'),
('After a loss','grief first-days support mothers fathers couples remembering faith work what-to-say pregnancy-after-loss reading'),
('Our family','isabelle book contact share')]
def cards(slugs):
    return '<div class="grid">'+''.join(f'<a class="tile" href="{s}.html"><span aria-hidden="true">→</span><b>{pages[s][0]}</b><small>{pages[s][1]}</small></a>' for s in slugs)+'</div>'
aliases={'worksheet':'printable trisomy 18 birth plan worksheet template PDF','work':'email to coworkers colleagues return office','what-to-say':'sympathy card condolence note messages','carrying-to-term':'pressure terminate termination continuing pregnancy carrying to term advocate second opinion specialists life limiting','mothers':'mother mom mum postpartum recovery birth losing baby Hope Mommies','expecting-together':'dad father husband during pregnancy partner ultrasound ultrasounds sonogram family time heartbeat','isabelle':'Elizabeth Taylor Bloomquist parents family birthday about us','hospital':'NICU neonatal intensive care nurse holding baby','fathers':'dad dads men father husband support friend coworker lunch skinmotion soundwave sound wave motion tattoo heartbeat recording','celebrating':'videos photos recordings heartbeat ultrasound keepsakes memories','remembering':'heartbeat tattoo video memories recording','couples':'marriage wife husband spouse partner','hope':'Christian faith Jesus Scripture gospel afraid God anger eternity Bible','pregnancy-after-loss':'trying again expectant rainbow baby pregnant fear','parent-support':'SOFT Abel Speaks Hope for Trisomy 13 and 18 mentor Texas family Spanish','birth-plan':'Carrying To Term SOFT workbook delivery PDF','support':'Share Hope Mommies MEND M.E.N.D. NICU Helping Hands Angel Gown GriefShare Cooper Project Comfort Cub Joyful Mourning The Morning Now I Lay Me Down to Sleep photography remembrance grief groups PSI Dads in Loss','research':'data studies AAP Pediatrics SOFT surgery registry full partial mosaic outcomes','trisomy-18':'Edwards syndrome chromosome screening NIPT genetic diagnosis prenatal','appointment':'ultrasound doctor consultation second opinion','home-care':'discharge children home school living caregiver','reading':'Holding On to Hope Nancy Guthrie Safe in the Arms of God John MacArthur Ours Eric Schumacher Bright Hope Erin Cushman Held Abbey Wedgeworth books Amazon miscarriage','book':'editorial reviews Elizabeth Taylor Bloomquist'}
import re
def directory():
    chunks=['<div class="search" hidden><label for="q">Search guides and organizations</label><input type="search" id="q" placeholder="Try SOFT, birth plan or dads" autocomplete="off"><p role="status" id="results"></p></div>']
    chunks.append('<nav aria-label="Resource topics" class="topics">'+''.join(f'<a href="#topic-{keys.split()[0]}">{title}</a>' for title,keys in groups)+'</nav>')
    listed=set()
    for title,keys in groups:
        chunks.append(f'<section class="group" id="topic-{keys.split()[0]}"><h2>{title}</h2>')
        for key in keys.split():
            label,h,d,b,_=pages[key]
            links=''
            if key not in ('book','reading'):
                for url,txt in re.findall(r'<a href="(https://[^"]+)">([^<]+)</a>',b):
                    if url not in listed:
                        links+=f'<li><a href="{url}">{txt}</a></li>'
                        listed.add(url)
            chunks.append(f'<div class="entry" data-terms="{escape(label+" "+aliases.get(key,""))}"><h3><a href="{key}.html">{h}</a></h3><p>{d}</p>'+('<ul>'+links+'</ul>' if links else '')+'</div>')
        chunks.append('</section>')
    return ''.join(chunks)
guide('resources','All resources','Find a guide or organization','Start with the question on your mind. We’ve gathered Christian ministries, medical resources and parent groups here. You can go straight to an organization or read a guide first. Outside organizations set their own eligibility, prices and privacy practices.',directory(),'parent-support birth-plan grief')
for key in ('hospital','home-care','appointment','birth-plan','trisomy-18','research','celebrating','expecting-together','prayer','parent-support','alongside'):
    assert not set(pages[key][4]).intersection(groups[4][1].split())
guide('about','About this site','A note from Isabelle’s parents','We’re Elizabeth and Taylor Bloomquist. We share our family’s experience and our Christian faith to offer companionship as you care for your child.','''
<h2>How to use these guides</h2>
<p>We write as parents. We don’t claim medical, genetic counseling, mental health or other professional credentials here. These pages offer general information, personal reflections and questions you might bring to a visit. They don’t provide individualized advice, diagnosis, treatment or therapy. Reading them doesn’t create a professional relationship with us.</p>
<p>Our experience can’t predict your child’s future. Please discuss your child’s care with qualified clinicians who know your family. A worksheet can help start that conversation. It doesn’t replace a care plan, consent or medical orders. In an emergency, contact local emergency services.</p>
<h2>Sources and outside support</h2>
<p>We link to research, ministries and parent groups so you can explore them directly. A link doesn’t imply a partnership, certification or endorsement of this site. Programs and eligibility can change. Check with each organization before relying on a service or sharing personal information.</p>
<h2 id="privacy">Our book and your privacy</h2>
<p>We wrote <cite>Our Hope for Isabelle</cite> and may receive royalties from sales. All our guides are free.</p>
<p>We use <a href="https://developers.cloudflare.com/web-analytics/data-metrics/data-origin-and-collection/">Cloudflare Web Analytics</a> to see which guides people visit and how quickly pages load. It works without analytics cookies. We leave analytics off the birth worksheet.</p>
<p>The birth worksheet runs in your browser and sends us no answers. Your device, printer or saved PDF may retain a copy. If you choose to contact us, Google Forms stores your message and reply address so we can respond. Our host may log visits. Other sites have their own privacy practices.</p>
''','isabelle resources hope')
printable={'appointment':'Print appointment questions','worksheet':'Print or save birth worksheet as PDF'}
clinical={'carrying-to-term','appointment','trisomy-18','research','hospital','home-care','birth-plan'}
BEACON = """<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "e23c1d9b580842d2818a5fb3c46d9584"}'></script><!-- End Cloudflare Web Analytics -->"""
def versioned(path):
    return path+'?v='+hashlib.sha256((out/path).read_bytes()).hexdigest()[:12]

def render(slug,title,desc,main):
    analytics = BEACON if base=='https://ourhopeforisabelle.com/' and slug!='worksheet' else ''
    scripts = "'self'" + (' https://static.cloudflareinsights.com/beacon.min.js' if analytics else '')
    connect = "'self' https://cloudflareinsights.com" if analytics else "'none'"
    policy = f"default-src 'none'; base-uri 'none'; form-action 'none'; img-src 'self'; style-src 'self'; script-src {scripts}; connect-src {connect}"
    tools = f'<script defer src="{versioned("tools.js")}"></script>' if slug in {*printable,'resources','what-to-say','work','alongside'} else ''
    for asset in ('family','cover'):
        start=f'<img src="{asset}.jpg"' if asset=='family' else '<img class="cover" src="cover.jpg"'
        if start in main:
            i=main.index(start)
            j=main.index('>',i)+1
            img=main[i:j].replace('<img ', '<img fetchpriority="high" ')
            main=main[:i]+f'<picture><source type="image/webp" srcset="{asset}.webp">{img}</picture>'+main[j:]
    path=slug+'.html' if slug else 'index.html'
    url=base+(path if slug else '')
    title=title+' | '+name if slug!='book' else name+' by Elizabeth and Taylor Bloomquist'
    data={'@context':'https://schema.org','@type':'WebPage' if slug else 'WebSite','name':title if slug else name,'url':url,'description':desc,'inLanguage':'en-US'}
    data['publisher']=[{'@type':'Person','name':n+' Bloomquist','url':base+'isabelle.html'} for n in ('Elizabeth','Taylor')]
    if slug in ('','isabelle','book','celebrating','carrying-to-term','hope'):
        data['author']=[{'@type':'Person','name':n+' Bloomquist','url':base+'isabelle.html'} for n in ('Elizabeth','Taylor')]
    if slug in ('','isabelle'):
        data['about']=[{'@type':'Thing','name':n} for n in ['Trisomy 18','Christian family support','Pregnancy and infant loss']]
    if slug=='isabelle':
        data['@type']='AboutPage'
    if slug=='book':
        data['mainEntity']={'@type':'Book','image':base+'cover.jpg','name':name,'isbn':'9798215334867','author':[{'@type':'Person','name':n+' Bloomquist'} for n in ['Elizabeth','Taylor']],'publisher':{'@type':'Organization','name':'Wood and Iron Publishing'},'datePublished':'2023-03-01','bookFormat':'https://schema.org/Paperback'}
    if slug:
        data['breadcrumb']={'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':name,'item':base},{'@type':'ListItem','position':2,'name':title.split(' | ')[0],'item':url}]}
        refs=list(dict.fromkeys(re.findall(r'href="(https://[^"]+)"',main)))
        if refs:data['mentions']=[{'@type':'WebPage','url':r.replace('&amp;', '&')} for r in refs if 'amazon.com/s?' not in r]
    if slug=='reading':
        data['mainEntity']={'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i,'item':{'@type':'Book','name':t,'author':[{'@type':'Person','name':n} for n in (['Elizabeth Bloomquist','Taylor Bloomquist'] if i==1 else [a])]}} for i,(t,a,*_) in enumerate(books,1)]}
    if slug:data['isPartOf']={'@type':'WebSite','name':name,'url':base}
    social = f'<meta property="og:image" content="{base}cover.jpg"><meta property="og:image:alt" content="Our Hope For Isabelle book cover">' if slug=='book' else f'<meta property="og:image" content="{base}family.jpg"><meta property="og:image:alt" content="Elizabeth and Taylor holding Isabelle">'
    urgent = '<p id="immediate-help">In the U.S., for immediate emotional support, call <a href="tel:988">988</a>, <a href="sms:988">text 988</a> or <a href="https://988lifeline.org/chat/">chat with a counselor</a>.</p>' if slug in ('grief','support','first-days','mothers','fathers','faith') else '<p><a href="support.html#immediate-help">Immediate emotional support (U.S.)</a></p>'
    title,desc=escape(title),escape(desc)
    (out/path).write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{policy}">\n<meta name="twitter:card" content="summary_large_image"><title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="alternate" type="text/markdown" href="{base}ai/guides/{slug or 'index'}">
<link rel="api-catalog" type="application/linkset+json" href="{base}.well-known/api-catalog">
<link rel="describedby" type="application/json" href="{base}ai/guides"><link rel="icon" href="mark.svg"><link rel="stylesheet" href="{versioned('style.css')}">
<meta name="referrer" content="no-referrer"><meta name="theme-color" content="#eff8fb">
{social}<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:site_name" content="{name}">
<script type="application/ld+json">{json.dumps(data,ensure_ascii=False)}</script>{tools}</head>
<body><a class="skip" href="#main">Skip to content</a><header><a class="brand" href="./"><img src="mark.svg" alt="" width="40" height="40">{name}</a><nav><a href="./#guides">Start here</a><a href="isabelle.html">Isabelle</a><a href="hope.html">Our faith</a><a href="resources.html">Resources</a><a href="book.html">The book</a></nav></header>
<main id="main">{main}</main>
<footer>{urgent}
<p>A Christian resource for families, rooted in hope in Jesus Christ. <a href="reading.html">Recommended books</a>. We write as Isabelle’s parents. <a href="about.html">About these guides &amp; their limits</a>.</p>
<p>© Elizabeth &amp; Taylor Bloomquist · <a href="contact.html">Contact us</a> · <a href="about.html#privacy">Privacy &amp; analytics</a></p></footer>{analytics}</body></html>''')
render('', 'Christian support for families facing trisomy 18','Your child is loved. Find Christian encouragement, birth planning tools and another parent to talk to after a trisomy 18 result.',f'''
<section class="welcome wrap"><div class="hello"><div><p class="tag">Christian support for families facing trisomy 18</p>
<h1>Your child is loved.<br><em>You’re welcome here.</em></h1>
<p class="intro">We’re Elizabeth and Taylor, Isabelle’s mom and dad. When we first heard the words “trisomy 18,” we had a little girl to love and more questions than we knew how to ask. Our hope is in Jesus Christ. We’re glad you found us.</p><div class="actions"><a class="btn" href="resources.html">Search all resources</a><a href="hope.html">What gives us hope</a></div></div><a class="portrait" href="isabelle.html" aria-label="Meet Isabelle"><img src="family.jpg" width="882" height="980" alt="Elizabeth and Taylor holding Isabelle"></a></div><h2 id="guides">What would help today?</h2>
{cards('trisomy-18 birth-plan hospital home-care alongside grief'.split())}
<p class="browse"><a href="carrying-to-term.html">Our decision to carry Isabelle</a> · <a href="expecting-together.html">For expectant dads</a> · <a href="parent-support.html">Talk to another parent</a> · <a href="appointment.html">Prepare for an appointment</a></p></section>
<section class="band"><div class="wrap"><h2>The day we found out we were having a girl</h2>
<p>We had chosen an early blood test because we were excited to find out if we were having a boy or a girl. We hadn’t expected the phone call Elizabeth got at work. On the report, Taylor kept looking at a little pink symbol in the corner. In the front yard of Elizabeth’s parents’ house, he asked Elizabeth if she still wanted to know. She did. We had two things to tell our family. Our baby might have trisomy 18. And we were having a daughter.</p><p>If you’re trying to figure out what to tell your family, it’s okay to start with the part you’re excited about.</p>
<div class="actions"><a href="celebrating.html">Celebrating your baby</a><a href="prayer.html">A prayer while you wait</a></div></div></section>
<section class="note"><h2>For the people beside you</h2><p>If a friend is grieving and you’re looking for words, here are <a href="what-to-say.html">messages you can adapt after a loss</a>.</p><a href="book.html#reviews">Read the book reviews →</a><p><a href="reading.html">Christian books for parents</a> · <a href="pregnancy-after-loss.html">Pregnancy after loss</a></p></section>''')
for slug,(label,h,desc,body,related) in pages.items():
    if slug=='book': body+='<p><a href="contact.html">Questions or bulk orders</a></p>'
    if slug!='book':
        body=re.sub(r'<blockquote>(.*?)</blockquote>',lambda m: '<blockquote><span class="prompt">'+('A prayer for today' if m[1].endswith('Amen.') else 'Words you could use')+'</span>'+m[1]+'</blockquote>',body,flags=re.S)
    action=f'<div class="tools" data-print="{printable[slug]}"></div>' if slug in printable else ''
    note='<p class="fine scope">From Isabelle’s parents · <a href="about.html">About these guides</a>. For advice about your child, ask your care team.</p>' if slug in clinical else ''
    related=[k for k in related if k not in (slug,'hope','isabelle','book','resources') and f'href="{k}.html"' not in body]
    suggestions='<section class="band"><div class="wrap"><h2>You might also want</h2>'+cards(related)+'</div></section>' if related else ''
    render(slug,h,desc,f'''<article class="{slug}"><p class="tag">{label if slug!='support' else 'After loss · U.S. resources'}</p><h1>{h}</h1><p class="intro">{desc}</p>{note}{body}
    {action}</article>
    {suggestions}''')
urls=[base+prefix+path for prefix in ('','es/') for path in ['',*[s+'.html' for s in pages]]]
(out/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls)+'</urlset>\n')
(out/'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: '+base+'sitemap.xml\n')
(out/'llms.txt').write_text('# '+name+'\n\n> Created by Isabelle’s parents, Elizabeth and Taylor Bloomquist. Christian family support rooted in Jesus Christ for trisomy 18, birth planning, parenting, grief and pregnancy after loss. No medical advice.\n\n## Directory\n\n- [All public guides in JSON]('+base+'ai/guides)\n- [About these resources]('+base+'about.html)\n- [API catalog]('+base+'.well-known/api-catalog)\n\n## Guides\n\n'+''.join(f'- [{v[1]}]({base}{s}.html): {v[2]}\n' for s in ['resources','isabelle']+[k for _,keys in groups for k in keys.split() if k!='isabelle'] for v in [pages[s]]))
(out/'404.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Page not found | {name}</title><body><h1>We couldn’t find that page.</h1><a href="{base}">Go to all family guides</a></body></html>')

from discovery import export
export(out,base,pages,groups)

from spanish import publish
publish(out,base,pages,groups,clinical,versioned,form_url)
