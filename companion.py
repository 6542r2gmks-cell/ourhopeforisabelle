"""Family companion pages and curated links."""
def expand(pages,guide):
    def extend(key,body,related=None):
        label,title,desc,text,links=pages[key]
        pages[key]=(label,title,desc,text+body,related.split() if related else links)
    guide('trisomy-18','We just got a result','We heard “trisomy 18.” What do we do first?','You can still tell someone you’re having a baby. You can ask them to celebrate with you and sit with you while you wait for answers. Both things can be true today.','''
<h2>What exactly did the test say?</h2>
<p>Look for the test name on the report. A high-risk result on a cell-free DNA screen (NIPT) is a reason to talk with your clinician. It does not confirm a diagnosis. If you already have a diagnostic result, ask a genetic counselor to explain the wording and what it means for your child.</p>
<blockquote>Could we read this report together? Which parts are certain, what might we learn next, and does anything need a decision today?</blockquote>
<p>Trisomy 18, also called Edwards syndrome, means there is extra genetic material from chromosome 18. It can affect growth, development and several organs. It can be life-limiting. Some children live for years. Ask which findings apply to your baby. <a href="https://medlineplus.gov/genetics/understanding/testing/nipt/">MedlinePlus on prenatal screening</a> · <a href="research.html">Understanding the evidence</a></p>
<p><a href="carrying-to-term.html">We want to continue the pregnancy. How do we find support?</a></p>
<h2>Telling our family</h2>
<p>We went to Elizabeth’s parents’ house after the appointment. Before we walked in, Taylor asked if Elizabeth still wanted to know whether we were having a boy or a girl. She did. We were having a daughter. Even with so much we didn’t know, we could tell our family how much we loved her.</p>
<h2>If you need another parent today</h2>
<p>On <a href="https://trisomy.org/expectant-parent/">SOFT’s expectant parent page</a>, choose “Connect with SOFT” and ask to speak with a parent. You can also download the free guide in English or Spanish. The guide includes a birth plan workbook.</p>
<blockquote>We’re expecting a baby and just heard the words trisomy 18. Could you introduce us to a parent who remembers waiting for answers?</blockquote>
''','appointment celebrating parent-support')
    guide('celebrating','During pregnancy','Celebrating your baby','When we think about expecting Isabelle, we often picture our little dachshund, Hank, on the couch with us.','''
<p>Hank would curl up against Elizabeth’s belly. She still remembers those kicks and cuddles. We read to her, played music for her and took her to the beach. We still love telling people about those evenings with Hank.</p>
<p>We believe God knew and loved our daughter long before we knew her name. Hearing the words “trisomy 18” didn’t change that. If you’ve been wondering whether it’s okay to feel excited about your baby while you’re still waiting for answers, it is.</p>
<h2 id="recordings">A few seconds you can play again</h2>
<p>On Isabelle’s birthday, Elizabeth took a video of our family singing “Happy Birthday” to her. A photograph can show you who was there. In a video, you can hear their voices, too.</p>
<p>If you’d like a recording of your baby’s heartbeat, ask the ultrasound team what they can share or let you record. At home, you could make a voice note of the two of you talking about what you saw, or take a short video of someone reading to your baby.</p>
<p>At the hospital, you can ask someone you trust to take a few pictures or a video so you can be in it, too. Check with the staff and anyone in the picture first. Keep a private copy of the original somewhere you can find it again.</p>
<p>It’s also okay to put the phone down and enjoy your baby.</p>
<h2>Isabelle’s baby shower</h2>
<p>Our friends gave us a shower we called a Gathering of Hope. We asked for donations to organizations that had helped us. One of the gifts our friends gave us that day was time to talk about our little girl.</p>
<h2>What would you enjoy sharing?</h2>
<p>Maybe there’s someone you’ve been wanting to tell about the first kick, or the name you keep coming back to. You can share that part of the day and leave the appointment for another conversation.</p>
<p>If you’d like to gather, a friend can take care of the invitations and let people know what would feel good to you. If you’d rather keep this time between you and your baby, we hope you enjoy picking out a song or reading a favorite book together.</p>
<p><a href="isabelle.html#birthday">Meet Isabelle and hear about her birthday</a></p>
''','alongside expecting-together prayer')
    guide('appointment','Preparing for a visit','Questions for a trisomy 18 appointment','If there’s time for only one question, try “What do we know about our baby specifically, and what will you help us decide next?”','''
<h2>Before you go</h2>
<p>Bring your report, a pen and, if you’d like, someone to take notes. Choose two or three questions. Ask whether a genetic counselor, maternal-fetal medicine specialist or newborn specialist can join you.</p>
<ul><li>Was this a screening or a diagnostic test? What would another test tell us, and what are its risks and timing?</li><li>What does the ultrasound tell you about our child’s heart, growth and other organs? What can’t it tell you?</li><li>Could we take home a picture, a short video or a recording of our baby’s heartbeat?</li><li>What options do we have now, and which decisions can wait?</li><li>Who will coordinate the next visit and send the records? What symptoms should prompt a call, and to whom?</li></ul>
<p>If you’re feeling pressured to revisit a decision, <a href="carrying-to-term.html#heard">here are words you can use</a>.</p>
<h2>When a recommendation feels too broad</h2>
<blockquote>Can you help us understand how our child’s findings, the risks of the procedure and this hospital’s experience each shaped your recommendation?</blockquote>
<p>A nurse at our insurance company encouraged us to reach out to specialists. Isabelle’s pediatric cardiologist helped us get a surgical consultation. If you’d like another opinion, ask who can review your child’s records and how quickly.</p>
<p><a href="https://trisomy.org/medical-professionals/">SOFT’s surgery registry</a> lists procedures families have reported. It can give you questions to ask a specialist. It cannot establish what a hospital offers today or compare outcomes between hospitals.</p>
<h2>Before leaving</h2><p>Read the next steps back to the team. Write down a name, a number and when you should hear back. Ask who can help with travel, insurance or childcare if appointments are far from home.</p>
''','birth-plan research parent-support')
    guide('birth-plan','Planning for birth','How do we write a birth plan for a baby with trisomy 18?','Start with what you want the team to know about your baby. Then ask your clinicians to help describe what might happen during labor, after delivery and if the plan changes.','''
<h2>Two places to start</h2>
<p><a href="https://carryingtoterm.org/your-birth-plan/">Carrying To Term’s online birth plan</a> is the tool we used when we were expecting Isabelle. Fill it out at your pace, then save, download or print it. Some sections discuss difficult possibilities. You can leave questions for your team.</p>
<p>Prefer paper? <a href="https://trisomy.org/wp-content/uploads/2024/11/Soft-Birth-Plan.pdf">Download SOFT’s birth plan (PDF)</a> or use its <a href="https://trisomy.org/expectant-parent/">English or Spanish parent guide</a>. SOFT also has <a href="https://trisomy.org/wp-content/uploads/2025/05/Updated_Soft-Birth-Plan_Spanish.pdf" lang="es">un plan de parto en español (PDF)</a>. Pick the format that’s easiest for you.</p>
<h2>What if we aren’t ready to decide?</h2>
<p>Bring a list of questions to a meeting with obstetrics and the newborn team. A written preference can change. Ask which decisions need medical orders and how your team will document them.</p>
<blockquote>Please call our baby by name. We want to be part of decisions as you learn more. If we’re in separate rooms, please tell us who will keep each of us updated.</blockquote>
<p><a class="btn" href="worksheet.html">Open the birth plan worksheet to print or save as a PDF</a></p>
<h2>Walk through more than one possibility</h2>
<ul><li>If our baby is stable, when could we hold them, take photos or try feeding with help?</li><li>If our baby needs help breathing, what options are available here? What benefits, burdens or uncertainties come with each?</li><li>If transfer is a possibility, where would our baby go? Who could go along?</li><li>How will you support comfort and time together during treatment? Can we meet the palliative care team to discuss our goals?</li><li>If delivery happens sooner than expected, what might change for the person giving birth and for our baby?</li></ul>
<h2>Who gets a copy?</h2><p>Ask your clinician to put the dated plan in the chart and share it with labor and delivery and the neonatal team. Pack a paper copy. When you arrive, ask the nurse which version they have.</p>
''','worksheet hospital expecting-together')
    guide('worksheet','Print or save privately','Printable birth plan worksheet for trisomy 18','Bring this page to your care team. This is a space for questions and preferences. It cannot replace medical orders or consent.','''
<p class="screen">Write here or print a blank copy. This page sends no answers to us and has no save feature. Print or save as a PDF before leaving. Your browser or printer may retain copies.</p>
<div class="sheet">'''+''.join(f'<label>{q}<textarea rows="2" autocomplete="off" spellcheck="false"></textarea><span class="paper"></span></label>' for q in [
'Our baby’s name and what we’d like you to know','What matters to us during labor and delivery','If our baby is stable, our hopes for the first hour','If our baby needs extra help, questions for the team','Comfort, feeding, holding, photos, visitors or prayer','If we are separated, who gets updates and how?','What is undecided? Who will follow up, and when?','Date, care team contact and where the current plan is kept'])+'</div>','birth-plan appointment hospital')
    guide('hospital','Our baby is here','Being with your baby in the NICU','Ask your nurse to introduce you to your baby’s day. Even with monitors and a busy room, there may be a familiar voice, a diaper change or a quiet moment that belongs to you.','''
<h2>What can I do as a parent today?</h2>
<blockquote>Can you show me what my baby likes and how I can tell when they need a break? Is there a care time I could be here for?</blockquote>
<p>Ask about holding, speaking softly, reading a book or participating in care when safe. If you can’t be there, ask how to call for updates and when the team makes rounds. When Elizabeth was recovering from surgery, the nurses set up an iPad beside her bed and another by Isabelle. We sang happy birthday to her that way. Ask whether your unit can help you see or talk to your baby while you’re apart.</p>
<h2>Let your baby hear your voice</h2>
<p>We spent so much time preparing questions for the people caring for Isabelle. There were things we wanted to say to her, too.</p>
<blockquote class="from-us">Pray together with your new family, let your child hear your voice, look deeply into their eyes, tell them you love them and embrace the emotions as they come.</blockquote>
<p class="fine"><cite>Our Hope for Isabelle</cite>, “In the Valley,” p. 36</p>
<p>If you can’t be beside your baby yet, ask whether someone can help you call or play a recording. A few words in your own voice are enough.</p>
<h2>At rounds</h2>
<ul><li>What went well overnight? What are we watching today?</li><li>What decisions are coming up? Which specialist knows this issue best?</li><li>How will we know if a treatment is helping? When will we review it together?</li><li>Could we have a family meeting if different teams have given us different answers?</li></ul>
<h2>For the parent away from the bedside</h2>
<p>Agree on one update time and one person to handle messages. Ask a social worker about a place to stay, meals, transportation or help getting paperwork to an employer. You also get to rest.</p>
''','home-care parent-support expecting-together')
    guide('home-care','Parenting at home','Life at home with a child who has trisomy 18','We gathered these questions for families preparing to bring a child home. They draw on parent resources from SOFT and are meant for discussion with your discharge team.','''
<p>Start with <a href="https://trisomy.org/resources/parenting-a-child/">SOFT’s resources for parents raising a child with trisomy</a>. Along with your child’s care needs, tell each new caregiver about the people, routines and songs your child loves.</p>
<h2>Before leaving the hospital</h2>
<p>Ask for a written plan specific to your child. Have the team watch you practice any skills or equipment you’ll need at home. Ask who to call after hours, which changes need urgent help, and what to do if supplies or power become unavailable.</p>
<h2>A page for the people who help</h2>
<ul><li>How our child communicates comfort, tiredness and distress.</li><li>What an ordinary day looks like, including favorite songs or games.</li><li>Where to find the team’s current care instructions and emergency plan.</li><li>Who coordinates appointments, equipment, prescriptions and refills.</li></ul>
<h2>Families with older children</h2>
<p>Ask your child’s care coordinator about early intervention, respite care, school supports or help finding other parents at a similar stage.</p>
<blockquote>Could you connect us with a family who knows what it’s like to coordinate care and still make time for ordinary family life?</blockquote>
''','parent-support alongside research')
    guide('parent-support','Talk to another parent','Finding another family after a trisomy 18 diagnosis','You can ask to talk to someone whose family is in a similar place. Tell the organization what you’d like to discuss, and what you aren’t ready to hear.','''
<h2>For a parent who’s been there</h2>
<p><a href="https://trisomy.org/expectant-parent/">SOFT</a> offers connections with other parents and information for expecting families. If your child is already here, try <a href="https://trisomy.org/resources/parenting-a-child/">SOFT’s parenting resources</a>.</p>
<blockquote>We’d like to hear about everyday life with a child who has trisomy 18. Could we speak with a family who has brought their baby home?</blockquote>
<h2>Finding support in Spanish</h2>
<p>SOFT offers <a href="https://trisomy.org/publicaciones-y-documentos-en-espanol/">family resources in Spanish</a>. Look under “Español” in <a href="https://trisomy.org/international-trisomy-support-groups-and-organizations/">SOFT’s international directory</a> for a Spanish-speaking Facebook group for families facing trisomy 13 or 18. Check who can see your posts before sharing family details.</p>
<h2>For ongoing support during pregnancy</h2>
<p><a href="https://abelspeaks.org/our-services/">Abel Speaks</a> offers mentorship and spiritual support for families continuing a pregnancy after a life-limiting diagnosis. Ask what they can offer in your area, including connections to other parents.</p>
<h2>For community and practical help</h2>
<p>We included Hope for Trisomy in our resource list. We can’t currently verify its request page or the availability of care packages.</p>
<p>For local help, ask a hospital social worker, your insurer’s case manager or a trusted church contact for one specific introduction. A parent can share experiences. Take decisions about treatment to your child’s clinicians.</p>
''','celebrating appointment home-care')
    guide('expecting-together','For dads and partners','How do we support each other while we wait?','You can be excited to become a parent and scared about the next call. A partner who wants to read every study and one who needs a quiet evening can still be on the same team.','''
<h2 id="ultrasounds">Every ultrasound was family time</h2>
<p class="tag">From Taylor, Isabelle’s dad</p>
<p>My advice to another dad is simple. Go with your wife to every ultrasound you can. I felt strongly about that when Elizabeth was pregnant with Isabelle, and I still do.</p>
<p>I wanted to be there for Elizabeth and help remember what the doctor said. What I hold on to now is that first glimpse of our little girl, the flutter on the screen and the sound of her heartbeat. The three of us were together.</p>
<blockquote class="from-us">I hold onto these memories firmly as quality family time.</blockquote>
<p class="fine"><cite>Our Hope for Isabelle</cite>, “New Lives,” p. 7</p>
<p>If you can’t be there, ask your wife what she’d like to share when you’re together again. Along with “What did the doctor say?” try asking, “What did you see our baby doing today?”</p>
<p><a href="celebrating.html#recordings">Saving a heartbeat recording, a video or a few words about your day</a></p>
<h2>When the call came</h2>
<p>Elizabeth was at work when the nurse called. Taylor didn’t understand what trisomy 18 meant yet. He knew he wanted to get to Elizabeth, so he left work to meet her.</p>
<p>Later, on a page full of test results, Taylor kept looking at a tiny pink symbol in the corner. He had just learned he was going to be a little girl’s dad.</p>
<p>Once we got home, Taylor’s engineering mind went straight to work. He wanted every study he could find about the test. His advice to another dad is to give yourself time to sit with your spouse first. The papers would still be there in a few hours.</p>
<h2>For the dad who wants to do something</h2>
<p>It can be easier to start making calls than to say you’re scared. Before you pick up the phone, ask what would help right now. It might be sitting together. Later, you could take notes at a visit, <a href="carrying-to-term.html">help arrange a consultation</a> or ask a friend to pray with you.</p>
<h2>Decide together how to hear news</h2>
<p>We didn’t always get the news together. Before a call, ask each other who wants to answer, whether to use speakerphone and what to do if one person is at work.</p>
<blockquote>Do you want me to tell you as soon as I hear, or should I ask the office to call us when we can be together?</blockquote>
<h2>If you’re the one making all the calls</h2>
<p>Choose someone who will ask about you, too. Ask them to walk with you or help with an errand. Talk about your baby if you’d like to. Your relationship with your child matters in its own right.</p>
<h2>Leave a little room for ordinary life</h2>
<p>Try ten minutes for appointment questions, then ask each other one thing you’re looking forward to sharing with your baby. If one of you wants to stop, pick a time to come back to the questions.</p>
''','prayer parent-support birth-plan')
    guide('alongside','For friends, family and church','What do I say when a friend’s baby has trisomy 18?','Start by welcoming their baby. Ask what they’d like to share before offering stories, advice or links.','''
<blockquote>I’m glad you told me about your baby. Have you chosen a name you’d like me to use? I’d love to hear whatever you want to tell me.</blockquote>
<h2>After an appointment</h2>
<blockquote>I can watch the kids Thursday or drive you to the hospital. Would either help? You don’t owe me an update afterward.</blockquote>
<p>Remember both parents. Ask permission before putting a name on a prayer list, posting a photo or organizing meals. Let the family choose what is public.</p>
<h2>For a church or small group</h2>
<p>Offer one point person for rides, meals, pet care or parking costs. Ask if they would like a visit, quiet company or prayer. A shower like <a href="celebrating.html">Isabelle’s Gathering of Hope</a> is one possibility. Let the parents choose whether to hold it.</p>
''','celebrating prayer expecting-together')
    guide('prayer','Christian encouragement','A prayer while waiting for news about your baby','When you don’t know what to ask for, you can begin with your baby’s name.','''
<h2>Elizabeth, in the delivery room</h2>
<p>Before surgery, Elizabeth’s nurse asked if she could pray for her. Elizabeth remembers being afraid that if she needed general anesthesia, she might miss the chance to meet Isabelle.</p>
<blockquote class="from-us">My dear nurse, prompted by the Spirit no doubt, whispered, “Jesus is here, Jesus is near,” and hugged me with the love of a sister in Christ. Jesus was near, and he was there.</blockquote>
<p class="fine">Elizabeth, <cite>Our Hope for Isabelle</cite>, p. 27</p>
<h2>Taylor, on the other side of the doors</h2>
<p>While Taylor waited to be called in, he wondered what was taking so long and whether the anesthesia was working. He points other husbands to Philippians 4:6 and gives them something specific to pray for in those minutes.</p>
<blockquote class="from-us">Pray for God’s peace to shine through you to your wife, God’s knowledge to guide the doctors, and his grace to protect your family. Give it to God and leave it at the door.</blockquote>
<p class="fine">Taylor, <cite>Our Hope for Isabelle</cite>, p. 28</p>
<h2>A prayer while you wait for news</h2>
<p>The two prayers below are adaptations for families waiting today. You can use your baby’s name and tell the Lord exactly what you’re asking him to do.</p>
<blockquote>Father, thank you for this child. You knew our baby long before we saw that first little heartbeat. I’m asking you to heal our baby, and I’m afraid of what the doctor might tell us. Please give the doctors wisdom. Give us the peace you promise in Christ Jesus, even while we’re waiting for answers. Help us hear each other’s concerns and bring them to you together. In Jesus’ name, Amen.</blockquote>
<h2>A prayer for a husband waiting outside the room</h2>
<blockquote>Lord, I want to be in there with my wife. I’m standing here trying to figure out what’s going on every time the door opens. Please watch over her and our baby. Give the doctors the knowledge they need to care for them. When I walk through that door, let my wife see your peace in me. In Jesus’ name, Amen.</blockquote>
<h2>When someone asks how to pray</h2>
<p>You can tell them the very thing you’re hoping for. Ask them to stay after they pray, or to call again after the appointment. If you’re the friend, ask permission first and use the name the parents give you.</p>
''','expecting-together alongside celebrating')
    guide('research','Evidence & family experience','What can trisomy 18 research tell us about our child?','A study can describe a group of children. Your child’s doctors can help you understand how closely that group resembles your baby.','''
<h2>Start with the report</h2>
<p><a href="https://medlineplus.gov/genetics/condition/trisomy-18/">MedlinePlus Genetics</a> explains full, mosaic and partial trisomy 18. Ask which form was identified and whether more testing is needed. The type of test, your child’s individual findings and their current health all matter.</p>
<h2>How should care decisions be made?</h2>
<p>The <a href="https://doi.org/10.1542/peds.2025-072719">American Academy of Pediatrics clinical report (2025)</a> calls for individualized decisions. The genetic diagnosis is relevant, but by itself should not rule out a particular treatment. Ask about potential benefits and burdens in your baby’s situation.</p>
<h2>Reading a study together</h2>
<p>Ask when the children were born, which forms of trisomy were included, and whether the researchers counted all pregnancies, live births or only children admitted to a particular hospital. The answers change what a percentage means.</p>
<details><summary>Optional reading · Ten-year survival data from Texas</summary>
<p>A <a href="https://pubmed.ncbi.nlm.nih.gov/40920381/">2025 study of the Texas Birth Defects Registry</a> included 503 babies born alive with trisomy 18 in 1999–2008. Of these, 43 (8.6%) lived to age ten. The researchers reported different estimates for full trisomy 18 (6.6%) and the smaller group with mosaic or partial trisomy 18 (43.8%).</p>
<p>These children were born many years ago. The study did not compare treatments in a randomized trial. It cannot predict an individual child’s life span or tell you which intervention to choose.</p></details>
<h2>What about other families’ experiences?</h2>
<p><a href="https://trisomy.org/medical-professionals/">SOFT’s parent-reported surgery registry</a> can help identify procedures to ask about. A list of reported cases cannot tell you the chances of success. Ask the specialist about recent local experience with children whose needs resemble your child’s.</p>
''','appointment parent-support home-care')
    guide('grief','After a loss','Grieving the loss of your baby','We’re so sorry. You can start with what needs attention today, talk with another parent or simply read a few words that fit how you feel.','''
<p><a class="btn" href="first-days.html">Help for the first days</a></p>
<h2>Which part feels hardest today?</h2>
<ul><li><a href="mothers.html">I’m a mother recovering from birth and missing my baby.</a></li><li><a href="fathers.html">I’m a father and people keep asking how everyone else is.</a></li><li><a href="couples.html">My spouse and I are grieving differently.</a></li><li><a href="support.html">I want a group, counselor or remembrance service.</a></li><li><a href="work.html">I have to go back to work.</a></li><li><a href="remembering.html">A birthday or due date is coming.</a></li><li><a href="faith.html">I don’t know how to pray right now.</a></li><li><a href="what-to-say.html">I want to help a grieving friend.</a></li></ul>
<h2>Do I have to pack away my baby’s things?</h2>
<p>You can leave them where they are, choose one thing to keep close, or ask a friend to help when you’re ready. You can also tell people who have offered to help that you want them to wait.</p>
''','first-days support remembering')
    extend('support','''
<h2>More groups and listening</h2>
<ul><li><a href="https://www.mend.org/nationwide-online-support-group">M.E.N.D.</a> offers online meetings for families after pregnancy and infant loss. Check which group fits.</li>
<li><a href="https://www.griefshare.org/">GriefShare</a> helps you find a local or online Christian grief group. These groups address many kinds of loss.</li>
<li><a href="https://www.themorning.com/podcast">The Joyful Mourning Podcast</a> offers conversations you can listen to privately when joining a group feels like too much.</li></ul>
<h2>Clothing and keepsakes</h2>
<p><a href="https://nicuhelpinghands.org/programs/angel-gown-program/urgent-angel-gown-requests/">NICU Helping Hands’ Angel Gown request</a> is for families seeking a burial garment. If timing is urgent, ask your nurse or social worker to help check availability.</p>
<p><a href="https://thecomfortcub.org/product/comfort-cub-single/">The Comfort Cub</a> is a weighted bear sold as a comfort item for adults. We haven’t been able to confirm whether The Cooper Project is currently taking requests for remembrance necklaces.</p>
''','grief faith reading')
    extend('book','''
<h2 id="reviews">Published reviews of Our Hope for Isabelle</h2>
<p>These reviews discuss our experience of infant loss. They reflect the reviewers’ opinions about the book.</p>
<ul><li><a href="https://readersfavorite.com/book-review/our-hope-for-isabelle">Readers’ Favorite · Christine Nguyen</a> considers why both parents wanted to write, especially for fathers.</li>
<li><a href="https://www.shelfreflection.com/blog/our-hope-for-isabelle">Shelf Reflection · Brittany Shields</a> describes reading the book while someone close to her faced a similar diagnosis.</li>
<li><a href="https://christianshelves.blogspot.com/2023/08/review-our-hope-for-isabelle.html">Christian Shelves</a> discusses how the memoir weaves Scripture into both parents’ accounts.</li>
<li><a href="https://www.onemoreexclamation.com/our-hope-for-isabelle/">One More Exclamation</a> reflects on reading the two parents’ perspectives side by side.</li></ul>
<p><a href="https://books2read.com/b/OurHopeForIsabelle">Find the book through Books2Read</a> · <a href="https://www.goodreads.com/book/show/123232331-our-hope-for-isabelle">Read community reviews on Goodreads</a></p>
''','celebrating resources reading')

    guide('carrying-to-term','Continuing the pregnancy','Carrying a baby with trisomy 18','We had decided to carry Isabelle. What we needed next was someone to help us plan for our daughter’s care.','''
<h2 id="heard">When we felt unheard</h2>
<p>At appointment after appointment, we were asked whether we wanted to terminate the pregnancy. We felt pressure to keep revisiting a decision we had already made. We believed God had entrusted Isabelle to us. For us, termination was never an option.</p>
<p>You may have had a very different conversation with your doctor. If you’re having trouble getting to the questions you came to ask, you can bring someone along to help you say what matters to you.</p>
<blockquote>We’ve decided to continue this pregnancy. Would you put that in our chart? We’d like to spend today talking about our baby’s care, my health and what we need to plan for next.</blockquote>
<h2>What changed for us</h2>
<p>A nurse at our insurance company encouraged us to reach out to a hospital with experience caring for children with chromosome conditions. Then we spoke with someone at <a href="https://carryingtoterm.org/womens-resources/">Carrying To Term</a>. Elizabeth remembers the relief of hearing the difference between “life-limiting” and “incompatible with life.” There was room in that conversation to talk about the time we might have with Isabelle.</p>
<p>Carrying To Term suggested specialists we could contact and encouraged us to meet with them. We reached out to every provider on the list. A pediatric cardiologist at our local children’s hospital arranged a consultation with a pediatric heart surgeon at Dell Children’s in Austin. We still didn’t know whether surgery would be possible. We had someone who would look at Isabelle’s heart and talk with us about her.</p>
<h2>What can we find out now?</h2>
<ul><li><strong>What did the test establish?</strong> A high-risk <a href="https://medlineplus.gov/genetics/understanding/testing/nipt/">NIPT screening result</a> alone cannot confirm trisomy 18. A genetic counselor can explain your report and the timing, risks and limits of diagnostic testing.</li>
<li><strong>What is specific to our baby?</strong> Trisomy 18 can be life-limiting. Some children live for years. The diagnosis alone cannot predict your child’s lifespan. Ask which findings are known and which may only become clear after birth. <a href="research.html">Read about the evidence</a>.</li>
<li><strong>Who can talk through the options?</strong> The <a href="https://doi.org/10.1542/peds.2025-072719">American Academy of Pediatrics’ clinical report</a> supports individualized decisions. The diagnosis alone should not rule out potentially life-prolonging treatment. Comfort-focused care is also an option. Ask about benefits, risks and comfort for your child with each approach.</li></ul>
<h2>One call to make</h2>
<p>Ask the office coordinating your pregnancy care to arrange a meeting with maternal-fetal medicine and the newborn team. If there’s a specific concern, ask which pediatric specialist can review the findings. If you’d like a second opinion, ask who can send the scans and when you can expect a reply.</p>
<blockquote>What can this hospital offer at delivery? If we need another center, can you help us make that connection? Is there anything about my health or our baby’s health that needs a decision today?</blockquote>
<h2>People and tools you can turn to</h2>
<p>We used <a href="https://carryingtoterm.org/your-birth-plan/">Carrying To Term’s birth plan</a>. You can save or print it and bring it to the meeting. If all you have today is a few questions, our <a href="worksheet.html">conversation sheet</a> has space for those.</p>
<p><a href="https://trisomy.org/expectant-parent/">SOFT</a> offers parent connections and guides for expectant families. <a href="https://abelspeaks.org/our-services/">Abel Speaks</a> offers mentorship and Christian support. You can ask to talk to a parent who remembers this part of pregnancy.</p>
<p>One of the things our friends did for us was throw Isabelle a baby shower. <a href="celebrating.html">We called it a Gathering of Hope.</a></p>
''','appointment birth-plan expecting-together')
    guide('mothers','I’m a mom','Recovering from birth and missing your baby','You may still be healing from delivery while people around you have gone back to their routines. You deserve care, too.','''
<h2>What Elizabeth remembers</h2>
<p>While Elizabeth was recovering from surgery, Isabelle’s night nurse brought supplies and helped her learn to pump. That same nurse called us in for Isabelle’s first bath. Elizabeth was grateful for the chance to do ordinary things for her daughter.</p>
<p>After we came home without Isabelle, a childhood friend who had lost a baby came over with a Hope Box. Elizabeth remembers the comfort of a Bible, a handwritten note and a friend who understood how lonely it could be to come home without your baby.</p>
<h2>When someone asks what you need</h2>
<p>It’s okay to ask for company, help making a call or time alone. You can change your mind when the day comes.</p>
<blockquote>Would you come with me to my follow-up appointment? I’d like someone to sit with me while I wait and help me remember what I wanted to ask.</blockquote>
<p>Ask your maternity team about recovery, milk production, symptoms that need immediate care and who to call after hours. You can ask the office to explain your loss to the staff before you arrive so you don’t have to repeat it at the desk.</p>
<h2>When you want to say your baby’s name</h2>
<p><a href="https://hopemommies.org/online-community">Hope Mommies</a> offers Christian community for mothers after loss. If a group feels like too much today, you might ask one friend to listen to a memory or <a href="faith.html">pray with you</a>.</p>
''','support faith remembering')
