"""Christian family support and book destinations shared by the guides."""
from html import escape
from urllib.parse import quote_plus

books = [
    ('Our Hope for Isabelle','Elizabeth and Taylor Bloomquist','https://books2read.com/u/3R0DDR?store=amazon&format=EBOOK','For parents reading together','Elizabeth and Taylor describe the same days from two perspectives. If the hospital chapters feel too close, begin with Chapter Five and ask each other what kind of support would help this week.'),
    ('Held','Abbey Wedgeworth','1784984779','After a miscarriage','Thirty-one short biblical reflections for someone grieving a miscarriage. Try one at a time. You can stay with the same reading for as long as you need.'),
    ('Ours','Eric Schumacher','1784989045','For a father grieving miscarriage','A father writes to other men about losing a baby and finding comfort in Scripture. A friend might offer to read it alongside you.'),
    ('Holding On to Hope','Nancy Guthrie','1414312962','When you have questions for God','Guthrie draws on the book of Job and her experience of loss. A place to begin if you want to bring hard questions to God.'),
    ('Bright Hope','Erin Cushman','B08GDKGHCR','When you can manage only a few minutes','Twenty-eight devotions for grief, drawing on the gospel, hymns and poetry. Elizabeth remembers this book among the gifts in her Hope Box.'),
    ('Safe in the Arms of God','John MacArthur','0785263438','When you wonder about eternity','A Christian pastor’s reading of Scripture about what happens when a child dies. Consider reading it with a pastor you trust.'),
]

def amazon(index):
    title,author,identifier,*_=books[index]
    link=identifier if identifier.startswith('https://') else 'https://www.amazon.com/dp/'+identifier
    search='https://www.amazon.com/s?k='+quote_plus(title+' '+('Bloomquist' if index==0 else author))
    label='Amazon Kindle via Books2Read' if index==0 else 'View on Amazon'
    return f'<div class="retail"><a class="btn" href="{escape(link)}" aria-label="{label} for {title}">{label}</a><a href="{search}" aria-label="Search Amazon for {title} by {author}">Search Amazon by title</a></div>'

def add_ministry(pages,guide):
    def add(key,body):
        label,h,d,b,r=pages[key]
        pages[key]=(label,h,d,b+body,r)
    shelf=''.join(f'<section class="volume"><p class="tag">{need}</p><h2>{title}</h2><p class="byline">by {author}</p><p>{why}</p>{amazon(i)}</section>' for i,(title,author,_,need,why) in enumerate(books))
    guide('reading','Books for families','Christian books for parents after pregnancy or infant loss','Our Hope for Isabelle and the five books recommended on page 97 offer different places to begin. Choose the question closest to yours today.',"""
<p>All the guides on this site are free. The links below go to books for sale. If you’d prefer to borrow one, ask a librarian for the title and author.</p>
<p><a href="faith.html">A short prayer for today</a> · <a href="support.html">Find a group or counselor</a></p>
"""+shelf+'<p>Prefer to listen? Try <a href="https://www.themorning.com/podcast">The Joyful Mourning Podcast</a>.</p>','faith couples book')
    add('book','''<h2>Elizabeth and Taylor’s testimony</h2>
<p>In <a href="https://theredeemed.com/grieving-with-joy-and-hope-for-eternity-through-infant-loss/">their own words at The Redeemed</a>, the Bloomquists share how their faith in Jesus Christ led them to help other families who choose to carry to term.</p>
<p><a href="reading.html">Browse the five Christian books recommended in the resource chapter</a></p>''')
    guide('hope','Our Christian faith','What do we mean by hope?','We believe Jesus Christ died and rose again. Our hope rests in his love for us and his promise of eternal life. That hope can live alongside an unanswered question, a medical decision or a tearful prayer.','''
<h2>Your baby matters today</h2>
<p>Elizabeth and Taylor learned that their baby might have trisomy 18 on the same day they learned they were expecting a daughter. They could pray for her health and still delight in being her parents. They called her Isabelle.</p>
<p>Genesis 1:27 speaks of people made in God’s image. Psalm 139:13–16 describes a child known by God in the womb. That’s why we believe your child’s worth is already settled, whatever the next appointment brings.</p>
<p><a href="celebrating.html">Ways to welcome your baby</a> · <a href="appointment.html">Questions to take to your care team</a></p>
<h2>What if I’m afraid to hope?</h2>
<p>You can ask God for the outcome you long for. You can also ask the doctor what might change and make a plan for your child. Planning for uncertainty is an act of care. A difficult outcome tells you nothing about how much faith a parent had.</p>
<blockquote>Jesus, you know our baby. You know how afraid I am. Please give us wisdom for the next decision and someone to walk with us today. Amen.</blockquote>
<h2>When you feel distant from God</h2>
<p>Psalm 13 gives words to someone asking how long God will seem far away. In John 11:32–36, Jesus weeps beside a family he loves. You can bring your questions to him without first finding a way to feel better.</p>
<p>For the promise behind the title of the book, read 1 Peter 1:3–5 and John 16:22. If reading feels hard, ask a friend to read a few lines aloud and stay with you afterward.</p>
<h2>Someone to sit with you</h2>
<p>If you’re continuing a pregnancy after a serious diagnosis, <a href="https://abelspeaks.org/our-services/">Abel Speaks</a> offers mentorship and spiritual support. You can also ask a pastor or hospital chaplain to meet you before the next appointment. Families of any faith are welcome to use every guide here.</p>
''','prayer parent-support alongside')
    guide('pregnancy-after-loss','Another pregnancy','Thinking about pregnancy after losing a baby','You can miss one child and hope for another. You can also be unsure whether you want to try again. No one else gets to set that timetable for you.','''
<h2>What if we feel ready at different times?</h2>
<p>In Chapter Six, Elizabeth describes wondering whether she could face another pregnancy. Before making plans she wanted to hear Taylor’s answer, too. You can start with a conversation that doesn’t have to end in a decision.</p>
<blockquote>What do you find yourself hoping for? What are you afraid might happen again? Could we pray about it and come back to this on Saturday?</blockquote>
<h2>Before the next appointment</h2>
<p>Ask your clinician about your recovery and whether it would help to review the previous diagnosis with a genetic counselor. If you’re pregnant again, ask how results will be shared, who can come with you and whom to call with concerns.</p>
<h2>When a familiar waiting room brings everything back</h2>
<p>Choose one person who knows why this appointment is hard. Ask them to sit with you or be ready for a call afterward. You can love this baby and still say the name of the child you miss.</p>
<blockquote>Father, you know the child I miss and the hopes I’m afraid to say aloud. Please stay close as I wait. Amen.</blockquote>
''','couples remembering prayer')
    add('support','''<h2>What helped Elizabeth when she came home</h2>
<p>A childhood friend who had also lost a baby brought Elizabeth a Hope Box. The Bible, handwritten note and other small gifts reminded her that another mother understood. If you’re supporting a family, ask whether they would welcome a Christian gift before arranging one.</p>
<p><a href="https://hopemommies.org/hope-boxes">Hope Mommies · Send a Hope Box</a> · <a href="reading.html">Find Bright Hope and the other books</a></p>''')
    add('work','''<h2>When work feels small beside what happened</h2>
<p>On pages 72–73, Taylor writes about struggling to see the point of his work and crying in conversations with mentors. He began using his commute to talk to God. Romans 12:15 gave him a way to think about tears shared with someone else.</p>
<blockquote>Could you meet me before my first shift? I’d like to pray together, and then I could use some help deciding what needs my attention first.</blockquote>''')
    add('fathers','''<h2>When everyone asks about your wife</h2>
<p>On page 71, Taylor describes what it felt like to hear that question repeatedly without a follow-up about him. You can answer for yourself, too.</p>
<blockquote>Thank you for thinking of her. I’ve had a hard week, too. Could we take a walk after church? I’d like to tell you about our baby.</blockquote>''')
    add('couples','''<h2>When one of you can pray and the other can’t</h2>
<p>Ask before praying aloud. One of you might read Psalm 13 while the other simply listens. If your spouse wants quiet, try holding hands or making breakfast together. You can ask a pastor to pray for you both without sharing details.</p>
<p><a href="pregnancy-after-loss.html">Talking about another pregnancy after loss</a></p>''')
    add('grief','''<h2>When prayer is hard</h2>
<p>Jesus wept beside people he loved (John 11:35). Your tears belong here. You can ask someone to pray for you, or choose <a href="reading.html">a short Christian reading</a> when you’re ready.</p>
<p><a href="pregnancy-after-loss.html">If you’re thinking about another pregnancy</a></p>''')
    add('trisomy-18','''<h2>If you want to pray before the next call</h2><p>Psalm 139 describes a child already known by God. You don’t need a confirmed result or a finished plan to pray for your baby. <a href="prayer.html">Here are words to borrow while you wait.</a></p>''')
    add('birth-plan','''<h2>Would you like prayer at the hospital?</h2><p>Ask who can contact your pastor or a hospital chaplain, including at night. You can include a hymn, Scripture passage or quiet time in the plan and name someone who can speak up for those wishes.</p>''')
    add('home-care','''<h2>A way your church can help</h2><p>Choose a task someone can repeat. A friend might bring dinner after therapy on Thursdays or sit with you while you make calls. Ask one person to coordinate so you don’t have to explain your child’s care to a whole group.</p>''')
    add('hospital','''<h2>A quiet visit at the bedside</h2><p>In Chapter Two, a member of the care team asked Elizabeth whether she could pray for her. If you would welcome that kind of support, ask your nurse how to reach a chaplain. You can also ask a friend to record a favorite hymn for you.</p>''')
