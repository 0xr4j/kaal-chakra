"""Read the central Sanskrit text of the Penn witnesses. Canvas numbers start at zero."""
from journey import Chapter, P


def verse(title, ref, leaf, words, english, hindi):
    book = {'1':49, '3':47, '8':46, '9':48}[ref.split('.')[0]]
    upper = leaf.endswith('v')
    scan = int(leaf[:-1]) - (not upper) + (book == 48)
    position = 'upper' if upper else 'lower'
    return P(title, 'Bhāgavata Purāṇa '+ref, book, scan,
             f'{leaf} · {position} leaf, main text', words, english, hindi)


ORIGINS = [
 Chapter('trimurti','ब्रह्मा · विष्णु · महेश','The lotus and the three names',
 'Brahmā looks in four directions. Beneath his seat is a stalk disappearing into water. How can he discover what holds him up?', [
 verse('Hari, Viriñci and Hara','1.2.23','10v','हरिविरिञ्चिहरेति संज्ञाः',
 'First a key to the names. In this Vaiṣṇava account one supreme person takes three names in relation to the qualities of nature. Hari (Viṣṇu) sustains, Viriñci (Brahmā) creates and Hara (Śiva or Maheśa) dissolves. The verse relates them to sattva, rajas and tamas respectively.',
 'भागवत के इस वैष्णव वर्णन में एक ही परम पुरुष के तीन नाम प्रकृति के गुणों से जुड़े हैं। सत्त्व से हरि यानी विष्णु पालन करते हैं, रजस् से विरिञ्चि यानी ब्रह्मा सृष्टि करते हैं और तमस् से हर यानी महेश संहार करते हैं।'),
 verse('A world on a stem','3.8.14–17','28v','चत्वारि मुखानि',
 'A lotus rises from the navel of the reclining Lord. Viṣṇu enters the lotus as its inner presence. Brahmā appears there, alone. As he turns to see what lies around him, four faces look out in the four directions.',
 'शयन करते भगवान की नाभि से कमल उठता है। विष्णु उसमें अन्तर्यामी रूप से प्रवेश करते हैं। उस पर प्रकट हुए ब्रह्मा को अपने सिवा कोई नहीं दिखता। चारों दिशाओं में देखने की चेष्टा से उनके चार मुख हो जाते हैं।'),
 verse('The first search goes down','3.8.18–21','29r','क एष योऽसौ',
 'Who am I on this lotus? What supports it in the water? Brahmā tries to answer by entering the channels of the stem. He cannot reach its root. He comes back to his seat, steadies his breath and turns his attention inward.',
 'इस कमल पर मैं कौन हूँ? जल में कमल किस पर टिका है? ब्रह्मा नाल के भीतर उतरते हैं। मूल तक न पहुँचकर वे वापस अपने आसन पर आते हैं, श्वास को संयमित करते हैं और ध्यान में बैठते हैं।'),
 verse('The four who decline','3.12.4–7','42v','सनकं च सनन्दं च',
 'Brahmā asks Sanaka, Sanandana, Sanātana and Sanatkumāra to bring forth offspring. The four seek liberation and decline. Brahmā tries to hold back his anger. The next birth comes from that very effort.',
 'ब्रह्मा सनक, सनन्दन, सनातन और सनत्कुमार को सन्तान उत्पन्न करने को कहते हैं। मोक्ष चाहने वाले चारों कुमार ऐसा नहीं करते। ब्रह्मा अपने क्रोध को रोकने का प्रयत्न करते हैं। इसी प्रसंग में अगला जन्म होता है।'),
 verse('Why the child is called Rudra','3.12.7–14','42v','कुमारो नीललोहितः',
 'A blue-red child appears between Brahmā’s brows. He cries and asks for names and places to live. Brahmā connects the name Rudra with his crying. His homes include the heart, the senses, the life breath, the sun and the moon.',
 'भौंहों के बीच से नीललोहित बालक प्रकट होता है। रोते हुए वह नाम और निवास माँगता है। ब्रह्मा उसके रोने से रुद्र नाम को जोड़ते हैं। निवासों में हृदय, इन्द्रियाँ, प्राण, सूर्य और चन्द्रमा भी हैं।'),
 verse('When creation threatens to consume itself','3.12.15–24','43r','तपसा',
 'Rudra produces beings like himself. They begin devouring the world. Brahmā asks him to stop and practise tapas. The narrative then names ten progenitors, including Marīci, Atri and Nārada. Keep this ten distinct from the seven sages appointed in a Manu’s period.',
 'रुद्र अपने ही समान प्रजा उत्पन्न करते हैं। जब वह जगत को खाने लगती है तो ब्रह्मा उन्हें रोककर तप करने को कहते हैं। आगे मरीचि, अत्रि और नारद सहित दस प्रजापतियों का वर्णन है। किसी मन्वन्तर के सप्तर्षियों की सूची अलग है।')
 ],'Brahmā still faces a practical problem. How can generations continue, and where will they live?'),
 Chapter('manu','स्वायम्भुव मनु · वराह','The first Manu and the submerged earth',
 'Two people stand before Brahmā. Before they can fill the earth with descendants, Manu needs to find the earth itself.',[
 verse('One body becomes two','3.12.52–57','45r','मनुः स्वायम्भुवः',
 'The two forms are Svāyambhuva Manu and Śatarūpā. The account names two sons, Priyavrata and Uttānapāda, and three daughters, Ākūti, Devahūti and Prasūti. This is the family of the first Manu.',
 'दो रूप हैं स्वायम्भुव मनु और शतरूपा। इनके दो पुत्र प्रियव्रत और उत्तानपाद तथा तीन पुत्रियाँ आकूति, देवहूति और प्रसूति हैं। यह पहले मनु का परिवार है।'),
 verse('Where could a family settle?','3.13.12–18','46r','वराहतोको',
 'Manu asks for a resting place for himself and the beings to come. Earth lies submerged. As Brahmā considers how to lift her, a tiny boar emerges from his nostril, scarcely the size of a thumb.',
 'मनु अपने और भावी प्रजा के लिए स्थान माँगते हैं। पृथ्वी जल में डूबी है। ब्रह्मा उसके उद्धार का उपाय सोच ही रहे हैं कि उनकी नासिका से अँगूठे जितना छोटा वराह शिशु निकलता है।'),
 verse('From a thumb to an elephant','3.13.19–29','46v','गजमात्रः',
 'Before the onlookers can decide who he is, the boar grows to the size of an elephant. His roar draws a response of praise from the sages. He searches by scent, then plunges into the water.',
 'दर्शक अभी विचार कर ही रहे हैं कि वराह हाथी जितने बड़े हो जाते हैं। उनकी गर्जना सुनकर ऋषि स्तुति करते हैं। वे गन्ध से पृथ्वी को खोजते हुए जल में उतरते हैं।'),
 verse('Earth on the tusks','3.13.30–34','47r','सितदन्तकोट्या',
 'The search reaches the submerged earth. Varāha lifts her on his tusks and rises. The animal features have carried the action all the way from the search by smell to the means of lifting the earth.',
 'वराह जल के नीचे पृथ्वी तक पहुँचते हैं। वे उसे दाढ़ों के सिरे पर उठाकर ऊपर आते हैं। पहले गन्ध से खोजने और फिर दाढ़ों से उठाने में वराह रूप का अर्थ खुलता है।')
 ],'The next Manu is a successor. To follow the story beyond this family we need a measure larger than a human generation.'),
 Chapter('manvantara','मन्वन्तर','Six Manus before the flood',
 'A yuga, a Manu’s reign and a day of Brahmā describe different spans. Follow the changes of Manu, Indra and the sages up to the churning.',[
 verse('Four ages make one cycle','3.11.18–21','40r','कृतं त्रेता द्वापरं च',
 'Kṛta, Tretā, Dvāpara and Kali form a set. The text counts the intervals on either side of each age too. With those dawns and twilights the whole comes to twelve thousand years of the gods.',
 'कृत, त्रेता, द्वापर और कलि चार युग हैं। प्रत्येक के आरम्भ और अन्त की सन्धियाँ भी गिनी जाती हैं। इनके सहित चारों युगों का कुल मान बारह हज़ार दिव्य वर्ष है।'),
 verse('Fourteen places in a day','3.11.22–26','40v','स्वं स्वं कालं मनुर्भुङ्क्ते',
 'A thousand four-age cycles make Brahmā’s day. Fourteen Manus succeed one another within it. The span assigned to each exceeds seventy-one cycles. A new Manu brings a new setting for the sages, gods and their ruler.',
 'ब्रह्मा के दिन में एक हज़ार चतुर्युग और क्रम से चौदह मनु होते हैं। एक मनु का काल इकहत्तर चतुर्युग से कुछ अधिक बताया है। मनु के साथ ऋषियों, देवों और इन्द्र का प्रसंग भी बदलता है।'),
 verse('01 · Svāyambhuva','8.1.1–5','1v','स्वायम्भुव',
 'Parīkṣit has already heard about the first Manu. His question about the others opens a new way of telling time. Śuka begins again with the family of Svāyambhuva, beginning with his daughters.',
 'परीक्षित पहले मनु का वृत्तान्त सुन चुके हैं। अब वे अन्य मन्वन्तरों के बारे में पूछते हैं। शुक फिर स्वायम्भुव के परिवार से आरम्भ करते हैं, जिसमें उनकी पुत्रियों की चर्चा है।'),
 verse('02 · Svārociṣa','8.1.19–21','3r','स्वारोचिष',
 'The second Manu, Svārociṣa, is a son of Agni. Rocana is Indra in his period. The text pauses to identify the sages of the period as well.',
 'दूसरे मनु स्वारोचिष अग्नि के पुत्र हैं। उनके काल में रोचन इन्द्र हैं। इस समय के ऋषियों का परिचय भी यहाँ मिलता है।'),
 verse('03 · Uttama','8.1.23–24','3v','तृतीय उत्तमो नाम',
 'Uttama, a son of Priyavrata, is third. Here the sons of Vasiṣṭha appear as the seven sages, and Satyajit as Indra.',
 'तीसरे मनु उत्तम प्रियव्रत के पुत्र हैं। उनके समय वसिष्ठ के पुत्र सप्तर्षि और सत्यजित इन्द्र बताए गए हैं।'),
 verse('04 · Tāmasa and the elephant','8.1.27–31','3v','तामस',
 'Uttama’s brother Tāmasa is fourth. The account singles out Hari’s rescue of the elephant king from a crocodile. Parīkṣit interrupts the succession to ask how that rescue happened.',
 'उत्तम के भाई तामस चौथे मनु हैं। उनके प्रसंग में हरि द्वारा गजेन्द्र को ग्राह से बचाने की बात आती है। परीक्षित मनुओं का क्रम रोककर इसी उद्धार की कथा पूछते हैं।'),
 verse('05–06 · Raivata and Cākṣuṣa','8.5.1–10','10v','षष्ठश्च चक्षुषः पुत्रः',
 'After the elephant story, Śuka returns to Raivata, brother of Tāmasa. In the sixth period, that of Cākṣuṣa, the account names Ajita. The clue to the next story is the mountain he holds on his back while the ocean turns.',
 'गजेन्द्र कथा के बाद शुक तामस के भाई रैवत का वर्णन करते हैं। छठे मनु चाक्षुष के प्रसंग में अजित का नाम आता है। समुद्र मथते समय वे अपनी पीठ पर पर्वत धारण करते हैं।')
 ],'The sixth period gives the churning its place in this narrative. Now the listener asks how a mountain came to rest on a back.')
]
