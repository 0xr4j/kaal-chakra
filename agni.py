"""Reading BH 54, image 2. Line numbers count the upper leaf only."""

VERSES = [
    ('1–2', 'अग्निमीळे पुरोहितं यज्ञस्य देवमृत्विजम् । होतारं रत्नधातमम् ॥',
     'agnim īḷe purohitaṃ yajñasya devam ṛtvijam | hotāraṃ ratnadhātamam',
     'मैं अग्नि की स्तुति करता हूँ, जो यज्ञ के पुरोहित, दिव्य ऋत्विज्, होता और रत्नों के श्रेष्ठ दाता हैं।',
     'I praise Agni, priest placed at the fore, divine celebrant of the sacrifice, invoker and foremost giver of treasures.'),
    ('2–3', 'अग्निः पूर्वेभिर्ऋषिभिरीड्यो नूतनैरुत । स देवाँ एह वक्षति ॥',
     'agniḥ pūrvebhir ṛṣibhir īḍyo nūtanair uta | sa devāṃ eha vakṣati',
     'अग्नि प्राचीन और नए ऋषियों के लिए भी स्तुत्य हैं। वे देवों को यहाँ लाएँगे।',
     'Agni is worthy of praise by the seers of old and by those of today. He will bring the gods here.'),
    ('3', 'अग्निना रयिमश्नवत् पोषमेव दिवेदिवे । यशसं वीरवत्तमम् ॥',
     'agninā rayim aśnavat poṣam eva dive-dive | yaśasaṃ vīravattamam',
     'अग्नि के द्वारा ऐसा धन मिले जो दिन-प्रतिदिन बढ़े, यश दे और वीरों से सम्पन्न हो।',
     'Through Agni may one gain wealth that flourishes day by day, glorious and rich in heroes.'),
    ('3–4', 'अग्ने यं यज्ञमध्वरं विश्वतः परिभूरसि । स इद्देवेषु गच्छति ॥',
     'agne yaṃ yajñam adhvaraṃ viśvataḥ paribhūr asi | sa id deveṣu gacchati',
     'हे अग्नि, जिस यज्ञ को आप चारों ओर से घेरते हैं, वही देवों तक पहुँचता है।',
     'Agni, the sacrifice you surround on every side is the one that reaches the gods.'),
    ('4', 'अग्निर्होता कविक्रतुः सत्यश्चित्रश्रवस्तमः । देवो देवेभिरा गमत् ॥',
     'agnir hotā kavikratuḥ satyaś citraśravastamaḥ | devo devebhir ā gamat',
     'अग्नि, जो होता हैं, जिनका संकल्प कवि जैसा है, जो सत्य हैं और अद्भुत कीर्ति वाले हैं, वे देव अन्य देवों के साथ आएँ।',
     'May Agni, the invoker with a poet’s resolve, true and splendid in renown, come as a god among the gods.'),
]


def hymn(image):
    verses = ''.join(f"""<article><span class="tag">Verse {i}　/　Upper leaf · {lines}</span>
<p lang="sa">{sa}</p><i>{latin}</i><p lang="hi">{hi}</p><p>{en}</p></article>"""
                     for i,(lines,sa,latin,hi,en) in enumerate(VERSES,1))
    return f"""<section id="agni"><span class="tag">Ṛgveda　/　Item 54 · 1v</span>
<h2>Five verses to Agni</h2><p class="lede">Start at the right end of the first line after the invocations. The fifth verse ends on line four. The scribe then returns to the opening words, separating them. Look for the repeated word Agni.</p>
<div class="parallel"><figure><a href="{image}"><img src="{image}" alt="Two leaves of Item 54, with the five verses on the upper one"></a>
<figcaption class="meta">Select to enlarge　↗　·　Count lines from the top of the upper leaf. These draft readings regularize spacing, verse divisions and spelling, and omit pitch marks. They are unsuitable as a guide to recitation.</figcaption></figure>
<div>{verses}</div></div></section>"""
