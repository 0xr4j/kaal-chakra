"""Each passage identifies an item, zero-based scan, position, and a short reading.
English and Hindi are editorial retellings. Never use an unlocated verse as evidence.
"""
from typing import NamedTuple


class Passage(NamedTuple):
    title: str
    citation: str
    book: int
    scan: int
    lines: str
    sanskrit: str
    english: str
    hindi: str


class Chapter(NamedTuple):
    slug: str
    heading: str
    name: str
    intro: str
    entries: list[Passage]
    boundary: str


P = Passage
CHAPTERS = [
Chapter('srishti', 'सृष्टि', 'Before there was a day',
    'How would you describe a beginning if even the difference between night and day did not yet exist? Follow the seven verses of the Nāsadīya hymn across three handwritten faces.',
    [
    P('Where could anything have been?', 'Ṛgveda 10.129.1', 45,118,'118v · upper leaf, lines 2–3',
      'नासदासीन्नो सदासीत्',
      'The hymn opens by taking away the two simplest answers. Neither non-being nor being was then. There was no expanse of air, no sky beyond. The poet asks what enclosed anything, where it was, and under whose protection. Even the deep water enters as a question.',
      'आरम्भ में न असत् था, न सत्। न अन्तरिक्ष था, न उसके पार आकाश। ऋषि पूछते हैं कि तब किसने किसे ढक रखा था, कहाँ और किसके आश्रय में? गहरे जल का उल्लेख भी पहले एक प्रश्न के रूप में आता है।'),
    P('The One breathes without wind', 'Ṛgveda 10.129.2',45,118,'118v · upper leaf, lines 3–5',
      'आनीदवातं स्वधया तदेकम्',
      'There is no death and no immortality. Nothing marks night off from day. The verse speaks of “that One” breathing by its own power, without wind. It gives the reader no personal name for this One. Naming it here would already be an interpretation.',
      'न मृत्यु थी, न अमरता। रात और दिन को अलग करने वाला कोई चिह्न भी नहीं था। फिर भी “वह एक” अपनी शक्ति से बिना वायु के साँस ले रहा था। इस मन्त्र में उसका कोई व्यक्तिनाम नहीं दिया गया।'),
    P('Darkness covers darkness', 'Ṛgveda 10.129.3',45,118,'118v · upper leaf, lines 5–6',
      'तम आसीत्तमसा गूळ्हमग्रे',
      'Darkness is hidden within darkness. All this is described as water without distinguishing marks. The verse then speaks of the One arising through the power of tapas. “Heat” is one way to render tapas here. The verse supplies no temperature or physical timescale.',
      'अँधकार को अँधकार ने ही ढक रखा था। सब कुछ ऐसा जल था जिसमें अलग-अलग रूप पहचाने नहीं जा सकते थे। फिर तपस् की महिमा से उस एक के प्रकट होने की बात आती है। यहाँ तपस् को ऊष्मा के अर्थ में भी पढ़ा जा सकता है।'),
    P('The first seed of mind', 'Ṛgveda 10.129.4–5',45,118,'118v line 6 → 119r lines 1–4',
      'कामस्तदग्रे समवर्तताधि',
      'Kāma, desire, arises. The poet associates it with the first seed of mind. The scene then shifts to the poets themselves. Searching in their hearts, they find a bond between being and non-being. A line stretches across. The hymn asks what was below and what was above.',
      'काम अर्थात् इच्छा प्रकट हुई। इसे मन का पहला बीज कहा गया। अब दृश्य बदलता है। कवि अपने हृदय में खोजकर सत् और असत् के बीच सम्बन्ध पाते हैं। एक रेखा आर-पार फैली है। नीचे क्या था और ऊपर क्या था?'),
    P('Who was there to tell us?', 'Ṛgveda 10.129.6–7',45,118,'119r · lower leaf, lines 4–6',
      'को अद्धा वेद क इह प्र वोचत्',
      'Who knows, and who here could declare where this unfolding began? The hymn puts the gods later than this unfolding. Their presence therefore leaves the first question open. The poet turns to an overseer in the highest heaven. The sentence is still unfinished at the bottom of the leaf.',
      'कौन जानता है और कौन यहाँ बता सकता है कि यह सृष्टि कहाँ से हुई? इस सूक्त में देवताओं को भी सृष्टि के बाद का कहा गया है। फिर दृष्टि परम आकाश में स्थित अध्यक्ष की ओर जाती है। पत्ते के अन्त तक वाक्य अभी पूरा नहीं हुआ।'),
    P('The last words are on the next leaf', 'Ṛgveda 10.129.7',45,119,'119v · upper leaf, very start of line 1',
      'यदि वा न वेद',
      'Read the end of the previous image together with the first letters here. The phrase allows one more possibility, “or perhaps he does not know.” It changes the ending. Even the witness in the highest heaven is left inside the question.',
      'पिछले चित्र की आखिरी पंक्ति को इस पत्ते की पहली पंक्ति से जोड़ें। अन्त में एक और सम्भावना बचती है — “या शायद वह भी नहीं जानता।” इस तरह परम आकाश के साक्षी पर भी प्रश्न खुला रहता है।'),
    ],'The next two hymns are parallel accounts of origins. Their images do not form a single sequence of events after verse seven.'),
Chapter('hiranyagarbha', 'हिरण्यगर्भ', 'The golden germ and the first year',
    'One hymn asks who sustained the earth. Another puts night, ocean and the year in a definite order. Read each from its own beginning.',
    [
    P('A golden beginning', 'Ṛgveda 10.121.1–2',45,107,'108r · lower leaf, lines 1–3',
      'हिरण्यगर्भः समवर्तताग्रे',
      'Hiraṇyagarbha, the golden germ, comes into being at the beginning. Once born, he is described as the sole lord of what exists. He holds earth and heaven in place. The next verse turns to the giver of life and strength, under whose shadow are both immortality and death.',
      'आरम्भ में हिरण्यगर्भ प्रकट हुआ। जन्म लेते ही उसे समस्त अस्तित्व का एकमात्र स्वामी कहा गया। उसने पृथ्वी और आकाश को धारण किया। अगले मन्त्र में जीवन और बल देने वाले की छाया में अमृत और मृत्यु दोनों रखे गए हैं।'),
    P('An offering and a question', 'Ṛgveda 10.121.3–5',45,107,'108r · lower leaf, lines 3–6',
      'कस्मै देवाय हविषा विधेम',
      'The hymn moves from creatures that breathe and blink to two-footed and four-footed beings, mountains and the ocean. Again the singers ask which deity should receive their offering. Watch for the recurring words kasmai devāya. The question holds the changing scenes together.',
      'श्वास लेने और पलक झपकाने वाले प्राणियों से वर्णन दो पैरों और चार पैरों वाले जीवों, पर्वतों और समुद्र तक पहुँचता है। बार-बार प्रश्न लौटता है कि हम किस देवता को हवि अर्पित करें।'),
    P('The waters bear a germ', 'Ṛgveda 10.121.7–10',45,108,'108v lines 2–6 → 109r line 1',
      'प्रजापते न त्वदेतान्यन्यो',
      'The waters carry a germ and bring forth Agni. The hymn asks about the one who looked over the waters as they bore the sacrifice. Its final verse changes the form of address. The singers speak directly to Prajāpati and ask for the fulfilment of what they desire in making the offering.',
      'जल गर्भ धारण करता है और अग्नि को जन्म देता है। यज्ञ को धारण करने वाले जल को किसने देखा? अन्तिम मन्त्र में कवि सीधे प्रजापति को सम्बोधित करते हैं और जिस कामना से हवि देते हैं उसकी पूर्ति चाहते हैं।'),
    P('Night comes before the year', 'Ṛgveda 10.190.1–2',45,154,'154v line 6 → 155r lines 1–2',
      'समुद्रादर्णवादधि संवत्सरो अजायत',
      'A different hymn begins with blazing tapas. From it come ṛta and satya, order and truth. Then come night and the surging ocean. From the ocean the year is born. The year orders days and nights. Notice the distinction between the first appearance of night and the later organisation of recurring days and nights.',
      'एक दूसरे सूक्त में तपस् से ऋत और सत्य उत्पन्न हुए। फिर रात्रि और लहरों वाला समुद्र आया। समुद्र से संवत्सर अर्थात् वर्ष का जन्म हुआ। उसने दिन और रात का विधान किया। पहली रात्रि और दिन-रात के नियमित क्रम को यहाँ अलग-अलग चरणों में रखा गया है।'),
    P('Sun and moon, as before', 'Ṛgveda 10.190.3',45,154,'155r · lower leaf, lines 2–3',
      'सूर्याचन्द्रमसौ धाता यथापूर्वमकल्पयत्',
      'The arranger sets out the sun and moon “as before”, then heaven, earth, the middle region and the luminous realm. The words yathāpūrvam invite a question. If this is a beginning, what does “as before” recall? The verse itself gives no count of earlier worlds.',
      'धाता ने सूर्य और चन्द्रमा को “पहले की तरह” व्यवस्थित किया। फिर द्युलोक, पृथ्वी, अन्तरिक्ष और प्रकाशमय लोक का उल्लेख है। यदि यह आरम्भ है तो “पहले की तरह” किस ओर संकेत करता है? इस मन्त्र में पुराने चक्रों की गिनती नहीं दी गई।'),
    ],'The Gītā gives its own account of repeated creation. Reading it next is a comparison across texts.'),
Chapter('kaala','काल','When worlds return',
    'Kṛṣṇa describes time on a scale where a thousand yugas make a single day. Another passage asks how a teaching survives when generations pass.',
    [
    P('A day and a night of Brahmā', 'Bhagavad Gītā 8.17',18,78,'78v · upper leaf, lines 2–4',
      'सहस्रयुगपर्यन्तम्',
      'Those who understand this day and night reckon a day of Brahmā as lasting a thousand yugas and the night as another thousand. A full pair therefore spans two thousand of the units used here. The verse gives no conversion into a modern calendar year.',
      'ब्रह्मा का एक दिन एक हज़ार युग का है और उतनी ही लम्बी रात है। इस प्रकार एक दिन और एक रात मिलाकर यहाँ प्रयुक्त इकाई के दो हज़ार युग होते हैं। इस श्लोक से कोई ईसवी तारीख नहीं निकलती।'),
    P('The same multitude wakes again', 'Bhagavad Gītā 8.18–19',18,78,'78v lines 4–5 → 79r lines 1–3',
      'भूत्वा भूत्वा प्रलीयते',
      'With daybreak, manifested things emerge from the unmanifest. At night they dissolve back into it. The next verse calls attention to the same multitude of beings, appearing again and again. Here the question is what returns when a world ends.',
      'दिन के आरम्भ में अव्यक्त से व्यक्त रूप प्रकट होते हैं। रात्रि आने पर वे फिर उसी में लीन हो जाते हैं। अगला श्लोक उसी प्राणि-समूह के बार-बार प्रकट होने और लीन होने पर बल देता है।'),
    P('What happens at the end of a kalpa?', 'Bhagavad Gītā 9.7–10',18,82,'82v lines 2–5 → 83r lines 1–5',
      'कल्पक्षये पुनस्तानि कल्पादौ विसृजाम्यहम्',
      'At the close of a kalpa, Kṛṣṇa says that beings enter his prakṛti, his nature. At the opening of another he sends them forth again. He describes himself as unattached to these actions. Under his oversight, prakṛti brings forth the moving and the unmoving.',
      'कृष्ण कहते हैं कि कल्प के अन्त में प्राणी उनकी प्रकृति में लीन होते हैं और अगले कल्प के आरम्भ में वे उन्हें फिर प्रकट करते हैं। वे इन कर्मों में अपनी अनासक्ति बताते हैं। उनकी अध्यक्षता में प्रकृति चर और अचर जगत को उत्पन्न करती है।'),
    P('A teaching passes from hand to hand', 'Bhagavad Gītā 4.1–3',18,41,'42r · lower leaf, lines 3–5, continued on 42v',
      'विवस्वान्मनवे प्राह मनुरिक्ष्वाकवेऽब्रवीत्',
      'In a conversation within the epic, Kṛṣṇa looks back. He taught yoga to Vivasvān, Vivasvān taught Manu, and Manu taught Ikṣvāku. This is a chain of teachers. The next leaf explains why it needs to be told again.',
      'महाभारत के संवाद में कृष्ण अतीत की बात करते हैं। उन्होंने विवस्वान को योग सिखाया, विवस्वान ने मनु को और मनु ने इक्ष्वाकु को। यहाँ शिक्षा के क्रम का वर्णन है। अगले पत्ते पर पता चलता है कि इसे फिर बताने की आवश्यकता क्यों हुई।'),
    P('Arjuna spots a problem with time', 'Bhagavad Gītā 4.2–5',18,42,'42v lines 1–5 → 43r lines 1–4',
      'अपरं भवतो जन्म',
      'The teaching known to royal sages was lost over a long interval. Arjuna asks how Kṛṣṇa, born later, taught Vivasvān, born earlier. Kṛṣṇa answers that both he and Arjuna have passed through many births. He remembers them, while Arjuna does not.',
      'लम्बे समय में राजर्षियों को ज्ञात यह योग लुप्त हो गया। अर्जुन पूछते हैं कि आपका जन्म बाद में हुआ तो आपने पहले जन्मे विवस्वान को कैसे सिखाया? कृष्ण उत्तर देते हैं कि दोनों के अनेक जन्म बीते हैं। वे उन्हें जानते हैं, अर्जुन नहीं।'),
    P('Why appear again?', 'Bhagavad Gītā 4.7–8',18,43,'43v · upper leaf, lines 1–5',
      'सम्भवामि युगे युगे',
      'Kṛṣṇa connects his appearance to the decline of dharma and the rise of adharma. He names three purposes — protecting the good, destroying wrongdoers and establishing dharma. These verses give a reason for recurring appearances. They do not supply a dated list of incarnations.',
      'धर्म की हानि और अधर्म की वृद्धि होने पर कृष्ण अपने प्रकट होने का कारण बताते हैं — साधुओं की रक्षा, दुष्कर्म करने वालों का विनाश और धर्म की स्थापना। यहाँ युग-युग में प्रकट होने का उद्देश्य दिया है।'),
    ],'The account of Manu leads to the name Ikṣvāku. The Rāmāyaṇa introduces Rāma through that same lineage. The intervening generations and a full four-yuga chronology remain open.'),
]
