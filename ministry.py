"""Christian family support and book destinations shared by the guides."""
from html import escape
from urllib.parse import quote_plus

books = [
    ('Our Hope for Isabelle','Elizabeth and Taylor Bloomquist','https://books2read.com/u/3R0DDR?store=amazon&format=EBOOK','For parents reading together','We each wrote about what it was like to be Isabelle’s parent. If the hospital chapters feel too close, begin with Chapter Five and ask each other what kind of support would help this week.'),
    ('Held','Abbey Wedgeworth','1784984779','After a miscarriage','Thirty-one short biblical reflections for someone grieving a miscarriage. Try one at a time. You can stay with the same reading for as long as you need.'),
    ('Ours','Eric Schumacher','1784989045','For a father grieving miscarriage','A father writes to other men about losing a baby and finding comfort in Scripture. A friend might offer to read it alongside you.'),
    ('Holding On to Hope','Nancy Guthrie','1414312962','When you have questions for God','Guthrie draws on the book of Job and her experience of loss. A place to begin if you want to bring hard questions to God.'),
    ('Bright Hope','Erin Cushman','B08GDKGHCR','When you can manage only a few minutes','Twenty-eight devotions for grief, drawing on the gospel, hymns and poetry. This was one of the books in the Hope Box a friend brought Elizabeth.'),
    ('Safe in the Arms of God','John MacArthur','0785263438','When you wonder about eternity','A Christian pastor’s reading of Scripture about the hope of heaven after the loss of a child. Consider reading it with a pastor you trust.'),
]

def amazon(index):
    title,author,identifier,*_=books[index]
    link=identifier if identifier.startswith('https://') else 'https://www.amazon.com/dp/'+identifier
    search='https://www.amazon.com/s?k='+quote_plus(title+' '+('Bloomquist' if index==0 else author))
    label='Amazon Kindle via Books2Read' if index==0 else 'View on Amazon'
    disclosure='<p class="fine">We wrote this book and may receive royalties from purchases.</p>' if index==0 else ''
    return disclosure+f'<div class="retail"><a class="btn" href="{escape(link)}" aria-label="{label} for {title}">{label}</a><a href="{search}" aria-label="Search Amazon for {title} by {author}">Search Amazon by title</a></div>'

def add_ministry(pages,guide):
    def add(key,body):
        label,h,d,b,r=pages[key]
        pages[key]=(label,h,d,b+body,r)
    shelf=''.join(f'<section class="volume"><p class="tag">{need}</p><h2>{title}</h2><p class="byline">by {author}</p><p>{why}</p>{amazon(i)}</section>' for i,(title,author,_,need,why) in enumerate(books))
    guide('reading','Books for families','Christian books for parents after pregnancy or infant loss','These are books we recommend to families, including the one we wrote together. Choose the question closest to yours today.',"""
<p>All the guides on this site are free. The links below go to books for sale. If you’d prefer to borrow one, ask a librarian for the title and author.</p>
<p><a href="faith.html">Prayers for grieving parents</a> · <a href="support.html">Find a group or counselor</a></p>
"""+shelf+'<p>Prefer to listen? Try <a href="https://www.themorning.com/podcast">The Joyful Mourning Podcast</a>.</p>','faith couples book')
    add('book','''<h2>Our testimony</h2>
<p>In <a href="https://theredeemed.com/grieving-with-joy-and-hope-for-eternity-through-infant-loss/">our testimony at The Redeemed</a>, we share how our faith in Jesus Christ led us to help other families who choose to carry to term.</p>
<p><a href="reading.html">Browse the five Christian books recommended in the resource chapter</a></p>''')
    guide('hope','Our Christian faith','What do we mean by hope?','We believe Jesus Christ died and rose again. Our hope rests in his love for us and his promise of eternal life. That hope can live alongside an unanswered question, a medical decision or a tearful prayer.','''
<h2>Your baby matters today</h2>
<p>We prayed for Isabelle’s health. We also chose her name, played music for her and celebrated the fact that we were going to be her parents. If you’re finding it hard to hold all of that together today, we understand.</p>
<p>Genesis 1:27 speaks of people made in God’s image. Psalm 139:13–16 describes a child known by God in the womb. That’s why we believe your child’s worth is already settled, whatever the next appointment brings.</p>
<p><a href="celebrating.html">Ways to welcome your baby</a> · <a href="appointment.html">Questions to take to your care team</a></p>
<h2>What if I’m afraid to hope?</h2>
<p>You can ask God for the outcome you long for. You can also ask the doctor what might change and make a plan for your child. Planning for uncertainty is an act of care. A difficult outcome tells you nothing about how much faith a parent had.</p>
<p>When we were praying for Isabelle, the mustard seed Jesus talked about in Matthew 17:20 mattered to us. Sometimes the faith we could muster felt that small. You can bring that much to Jesus today.</p>
<p><a href="prayer.html">Pray with us while you wait</a></p>
<h2>When you feel distant from God</h2>
<p>Psalm 13 gives words to someone asking how long God will seem far away. In John 11:32–36, Jesus weeps beside a family he loves. You can bring your questions to him without first finding a way to feel better.</p>
<p>Two passages we hold close are Romans 5:1–5 and John 16:22. If reading feels hard, ask a friend to read a few lines aloud and stay with you afterward.</p>
<details><summary>Our hope of seeing Isabelle again</summary><p>We believe Jesus died for our sins and rose again. Through him we have forgiveness and the promise of eternal life. When we speak of eternity, we’re thinking of someone we love. We believe Isabelle is with Jesus and that one day we will see our daughter again.</p><p>We miss her. We can say that and still trust the promise of joy in John 16:22.</p></details>
<h2>Someone to sit with you</h2>
<p>If you’re continuing a pregnancy after a serious diagnosis, <a href="https://abelspeaks.org/our-services/">Abel Speaks</a> offers mentorship and spiritual support. You can also ask a pastor or hospital chaplain to meet you before the next appointment. Families of any faith are welcome to use every guide here.</p>
''','prayer parent-support alongside')
    guide('pregnancy-after-loss','Another pregnancy','Thinking about pregnancy after losing a baby','You can miss one child and hope for another. You can also be unsure whether you want to try again. No one else gets to set that timetable for you.','''
<h2>What if we feel ready at different times?</h2>
<p>As we grieved for Isabelle, we had questions that were hard to say out loud. What if we couldn’t conceive again? What if we lost another baby? Elizabeth wanted to know how Taylor felt before making plans. We needed time to talk and pray together. Your answer can be different from ours.</p>
<blockquote>What do you find yourself hoping for? What are you afraid might happen again? What would you like me to pray for?</blockquote>
<h2>Before the next appointment</h2>
<p>Ask your clinician about your recovery and whether it would help to review the previous diagnosis with a genetic counselor. If you’re pregnant again, ask how results will be shared, who can come with you and whom to call with concerns.</p>
<h2>When a familiar waiting room brings everything back</h2>
<p>Choose one person who knows why this appointment is hard. Ask them to sit with you or be ready for a call afterward. You can love this baby and still say the name of the child you miss.</p>
<h2>Praying together when you’re ready at different times</h2>
<p>During another pregnancy, Taylor was trying to figure out how to reassure Elizabeth in the ultrasound room. She was the one who smiled at him and reminded him that the Lord was in control. Taylor had been so concerned with being strong for his family that he needed that reminder himself.</p>
<blockquote class="from-us">Write a prayer for you as a couple and for each spouse to gain the wisdom, discernment, and peace you need to take the next step together.</blockquote>
<p class="fine"><cite>Our Hope for Isabelle</cite>, “Walking in Faith,” p. 87. One way to begin that exercise is below.</p>
<blockquote>Father, you know how much we miss our child. You know what each of us longs for and what we’re afraid to tell each other. Give me the patience to listen to my spouse without trying to convince them to feel the way I do. Give us discernment as we consider another pregnancy. Help us trust you with the things we can’t settle tonight. In Jesus’ name, Amen.</blockquote>
''','couples remembering prayer')
    add('support','''<h2>What helped Elizabeth when she came home</h2>
<p>One of Elizabeth’s childhood friends had lost a baby, too. She came over with a Hope Box. The Bible, handwritten note and other small gifts reminded her that another mother understood. If you’re supporting a family, ask whether they would welcome a Christian gift before arranging one.</p>
<p><a href="https://hopemommies.org/hope-boxes">Hope Mommies · Send a Hope Box</a> · <a href="reading.html">Find Bright Hope and the other books</a></p>''')
    add('work','''<h2>What happened on the drive to work</h2>
<p class="tag">From Taylor, Isabelle’s dad</p>
<p>At home I was concerned about Elizabeth. At work I had a job to do. That left me with the drive to and from work to process a lot of my own grief. Sometimes I listened to the Bible. Other times I prayed out loud, occasionally angry. There were also days I cried or listened to very loud rock music.</p>
<p>I didn’t walk into a meeting with a mentor expecting to end up in tears. I also happen to have one of those faces where everybody can tell I’ve been crying for the next ten or fifteen minutes. Lucky me.</p>
<p>Romans 12:15 tells us to weep with those who weep. At some point you may be the one doing the weeping. I found that using my commute to give everything to the Lord helped me worry a little less about who noticed my eyes were red when I walked in.</p>''')

    add('couples','''<h2>When one of you can pray and the other can’t</h2>
<p>Ask before praying aloud. One of you might read Psalm 13 while the other simply listens. If your spouse wants quiet, try holding hands or making breakfast together. You can ask a pastor to pray for you both without sharing details.</p>
<p><a href="pregnancy-after-loss.html">Talking about another pregnancy after loss</a></p>''')
    add('grief','''<h2>When prayer is hard</h2>
<p>We believe Isabelle is with Jesus and that we will see her again. We still miss our daughter. Jesus wept beside people he loved (John 11:35). Your tears belong here. You can ask someone to pray for you, or choose <a href="reading.html">a short Christian reading</a> when you’re ready.</p>
<p><a href="pregnancy-after-loss.html">If you’re thinking about another pregnancy</a></p>''')
    add('trisomy-18','''<h2>If you want to pray before the next call</h2><p>Psalm 139 describes a child already known by God. You don’t need a confirmed result or a finished plan to pray for your baby. <a href="prayer.html">Here are words to borrow while you wait.</a></p>''')
    add('birth-plan','''<h2>Would you like prayer at the hospital?</h2><p>Ask who can contact your pastor or a hospital chaplain, including at night. You can include a hymn, Scripture passage or quiet time in the plan and name someone who can speak up for those wishes.</p>''')
    add('home-care','''<h2>A way your church can help</h2><p>Choose a task someone can repeat. A friend might bring dinner after therapy on Thursdays or sit with you while you make calls. Ask one person to coordinate so you don’t have to explain your child’s care to a whole group.</p>''')
    add('hospital','''<h2>A quiet visit at the bedside</h2><p>Just before Isabelle’s delivery, Elizabeth’s nurse asked if she could pray for her. We still remember that kindness. If you would welcome that kind of support, ask your nurse how to reach a chaplain. You can also ask a friend to record a favorite hymn for you.</p>''')
    guide('isabelle','Our family','Meet Isabelle','We’re Elizabeth and Taylor Bloomquist. Isabelle is our firstborn daughter. We’d love to tell you a little about her.','''
<h2 id="birthday">Sprinkles on her birthday</h2>
<p>On the day Isabelle was born, Elizabeth sent her sister out for cupcakes. She came back with sprinkles. We had a birthday to celebrate.</p>
<p>Isabelle was in the NICU and Elizabeth was still in recovery. The nurses set up an iPad beside each of them. Our family crowded around the screen and sang “Happy Birthday.” Later that night, when Elizabeth got to hold her for the first time, she sang it again.</p>
<h2>Some of our favorite memories</h2>
<p>There were evenings when Elizabeth could feel Isabelle kicking while our dachshund, Hank, curled up against her belly. We took her to the beach, played her music and brought her along to a family wedding.</p>
<p>We got to help with her first bath. Isabelle did <em>not</em> enjoy being wet and cold. We remember her long, lean legs, her feet and those impossibly tiny fingernails.</p>
<details><summary>Our goodbye to Isabelle and the days afterward</summary>
<p>Isabelle had trisomy 18. On her fourth day with us, we said goodbye to our little girl. We held her in a soft white blanket embroidered with her name. We kissed her and sang “Jesus Loves Me,” changing the words to “Jesus loves you.”</p>
<p>After we came home, a friend who had lost a baby brought Elizabeth a Hope Box. Later, with help from others, we raised enough for about sixty boxes for other mothers. We could do something together out of our love for Isabelle.</p>
<p>If you’ve lost your baby, <a href="grief.html">we’ve set aside a place for you here</a>.</p></details>
<h2>Why we’re here</h2>
<p>When we first heard “trisomy 18,” we wanted to know who would help us care for our daughter. We needed people who would learn her name, take our questions seriously and be glad with us that she was here.</p>
<p>We believe Jesus Christ knows and loves your child. We can tell you what happened in our family. Your child will have experiences of their own.</p>
<p>If you’re waiting for answers, you can <a href="parent-support.html">ask to talk to another parent</a> or <a href="appointment.html">take a few questions to your next visit</a>. We also wrote <cite>Our Hope for Isabelle</cite> for parents who want to read together.</p>
<p class="signature">Elizabeth &amp; Taylor<br><small>Isabelle’s mom and dad</small></p>
''','celebrating hospital prayer')
