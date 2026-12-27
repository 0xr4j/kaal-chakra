"""Two branches of Svāyambhuva’s family and a separately attributed kāvya."""
from journey import Chapter, P
from purana import verse


def poem(title, ref, leaf, words, en, hi):
    upper = leaf.endswith('v')
    scan = int(leaf[:-1]) - (not upper)
    position = 'upper' if upper else 'lower'
    return P(title, 'Kumārasambhava · '+ref, 52, scan, f'{leaf} · {position} leaf',
             words, en, hi)


DAKSHA = Chapter('daksha','दक्ष यज्ञ · सती','The seat left empty',
 'Prasūti’s branch · The quarrel begins long before Satī reaches her father’s sacrifice. In the first assembly, what matters is who stands up. In the second, it is whose share is missing.',[
 verse('The daughter who links the families','4.1 · closing verses','4v','सती',
 'Prasūti, daughter of Svāyambhuva Manu, marries Dakṣa. Among their daughters is Satī, given in marriage to Bhava, another name for Śiva. The family register mentions her death first. The question of how it happened opens the next chapter.',
 'स्वायम्भुव मनु की पुत्री प्रसूति का विवाह दक्ष से होता है। उनकी पुत्रियों में सती हैं जिनका विवाह भव अर्थात् शिव से होता है। वंशवर्णन में पहले सती के देहत्याग का उल्लेख आता है। आगे प्रश्न उठता है कि ऐसा क्यों हुआ।'),
 verse('An assembly rises','4.2.4–9','5r','दक्ष',
 'As Dakṣa enters an assembly of the progenitors, the gathering rises apart from Brahmā and Śiva. Dakṣa accepts Brahmā’s precedence. He expects his son-in-law to stand in greeting, and reads the stillness of Śiva as contempt.',
 'प्रजापतियों की सभा में दक्ष के आने पर ब्रह्मा और शिव को छोड़कर सब उठते हैं। दक्ष ब्रह्मा की वरिष्ठता स्वीकार करते हैं। दामाद से वे उठकर अभिवादन की आशा रखते हैं और शिव के बैठे रहने को अपना अपमान समझते हैं।'),
 verse('Excluded from the share','4.2.17–19','5v','भागं',
 'Dakṣa declares that Bhava will receive no portion of the sacrifice alongside the gods. He leaves despite efforts to stop him. Nandīśvara responds in anger. A quarrel over a greeting has become a dispute about participation in worship.',
 'दक्ष कहते हैं कि देवताओं के साथ भव को यज्ञ का भाग नहीं मिलेगा। रोके जाने पर भी वे चले जाते हैं। नन्दीश्वर क्रोध में उत्तर देते हैं। अभिवादन से आरम्भ हुआ विवाद अब यज्ञ में भागीदारी का है।'),
 verse('An invitation heard in the sky','4.3.1–7','7r','विमान',
 'Much later Dakṣa undertakes another great rite. Satī learns of it from travellers in the sky. She sees the women travelling with their husbands and turns to Śiva. She too wants to go home.',
 'बहुत समय बाद दक्ष एक बड़े यज्ञ का आयोजन करते हैं। आकाशमार्ग से जाते लोगों की बातों से सती को समाचार मिलता है। पतियों के साथ जाती स्त्रियों को देखकर वे शिव से अपने मायके जाने की इच्छा कहती हैं।'),
 verse('Can a daughter need an invitation?','4.3.13–17','8r','अनाहुता',
 'Satī argues that close family may visit uninvited. Śiva grants the point but asks whether the welcome of kin survives when pride and anger intervene. He remembers how Dakṣa looked at him in the assembly.',
 'सती कहती हैं कि अपने लोगों के यहाँ बिना बुलाए भी जा सकते हैं। शिव इस बात को मानते हैं पर पूछते हैं कि अभिमान और क्रोध आ जाएँ तो क्या वही आत्मीयता रहती है। उन्हें सभा में दक्ष का व्यवहार याद है।'),
 verse('Her mother comes forward','4.4.5–10','9v','मातृ',
 'Satī goes. Fear of Dakṣa keeps most of the gathering silent, while her mother and sisters greet her. She sees the sacrifice has no offering for Rudra. Even the honours offered to her cannot make that absence bearable.',
 'सती जाती हैं। दक्ष के भय से अधिकांश लोग चुप हैं। माँ और बहनें स्वागत करती हैं। यज्ञ में रुद्र का भाग नहीं है। अपने लिए मिला आदर भी उस कमी को सहने योग्य नहीं बनाता।'),
 verse('Two syllables','4.4.11–14','10r','शिव',
 'Satī answers her father in the assembly. She contrasts those who search out faults with those who enlarge even a small virtue in another person. Then she dwells on the two syllables of Śiva’s name, the very name her father rejects.',
 'सती सभा में पिता को उत्तर देती हैं। वे दूसरों के दोष तलाशने वालों और छोटे से गुण को भी बड़ा करके देखने वालों में भेद करती हैं। फिर वे शिव नाम के दो अक्षरों की महिमा बताती हैं जिनसे पिता द्वेष रखते हैं।'),
 verse('Satī leaves her body','4.4.23–27','11v','समाधि',
 'Satī rejects the body she received from Dakṣa. She sits facing north, gathers her awareness and fixes it on her husband. The narrator describes the fire arising from her concentration. This telling locates the fire within her.',
 'सती दक्ष से प्राप्त देह को त्यागने का निश्चय करती हैं। वे उत्तर की ओर मुख करके बैठती हैं और मन को अपने पति में लगाती हैं। इस वर्णन में देह को भस्म करने वाली अग्नि उनकी अपनी समाधि से उत्पन्न होती है।'),
 verse('A lock of hair strikes the ground','4.5.1–5','12v','जटां',
 'Nārada brings the news. Śiva tears out a matted lock and strikes the ground with it. A formidable being rises and asks for his task. Śiva sends him with his attendants against the sacrifice.',
 'नारद समाचार लाते हैं। शिव एक जटा उखाड़कर धरती पर पटकते हैं। उससे एक विकराल पुरुष प्रकट होकर आज्ञा माँगता है। शिव उसे गणों सहित यज्ञ का विध्वंस करने भेजते हैं।'),
 verse('Vīrabhadra at the altar','4.5.22–26','14r','वीरभद्र',
 'Vīrabhadra cannot sever Dakṣa’s head with his weapon. He turns to the apparatus used at the sacrifice itself. He casts the severed head into the southern fire. The company leaves the devastated enclosure.',
 'वीरभद्र पहले अपने शस्त्र से दक्ष का सिर नहीं काट पाते। फिर वे यज्ञ में प्रयुक्त साधन को ही काम में लेते हैं। सिर दक्षिणाग्नि में डाल दिया जाता है और गण उजड़ी हुई यज्ञशाला छोड़ देते हैं।'),
 verse('A goat’s head and a second chance','4.7.1–8','17v','श्रीमहादेव उवाच',
 'Śiva tells Brahmā that he treated the offence as a lesson. He prescribes remedies for those injured. Dakṣa is to have the head of a goat. When the head is joined and Śiva looks upon him, Dakṣa rises as if from sleep.',
 'शिव ब्रह्मा से कहते हैं कि दण्ड शिक्षा के लिए था। वे घायलों को ठीक करने के उपाय बताते हैं। दक्ष के लिए बकरे का सिर तय होता है। सिर जुड़ने और शिव की दृष्टि पड़ने पर दक्ष मानो नींद से उठते हैं।'),
 verse('The share restored','4.7.56–59','22v','रुद्रं च स्वेन भागेन',
 'The closing lines record Rudra receiving his own portion. What Dakṣa denied at the first assembly is restored at the end of the rite. The narrator then follows Satī beyond the destruction of her body.',
 'समापन में रुद्र को उनका अपना यज्ञभाग दिया जाता है। पहली सभा में दक्ष ने जो छीनना चाहा था वह अन्त में लौटता है। फिर कथावाचक सती के देहत्याग के आगे की बात कहते हैं।')
 ],'The next two verses connect Satī to the mountain household. A Sanskrit poem expands this brief notice into the story of Umā’s choice.')


PARVATI = Chapter('parvati','पार्वती · उमा','The daughter of the mountain',
 'The Purāṇa gives two verses to the return of Satī. From the second reading onward we follow Kālidāsa’s Sanskrit poem. Its dialogue and images belong to the poet’s telling.',[
 verse('Born to Menā','4.7.58–59','22v','मेनायामिति शुश्रुम',
 'Maitreya says he has heard that Satī was born again to Menā, wife of the mountain king. Ambikā chooses Bhava again. He compares their bond to a power that returns to its source.',
 'मैत्रेय कहते हैं कि उन्होंने सुना है कि सती पर्वतराज की पत्नी मेना के गर्भ से फिर जन्मीं। अम्बिका ने फिर भव को वरण किया। उनके सम्बन्ध को अपनी मूल शक्ति से जुड़ने की उपमा मिली है।'),
 poem('Two names for a daughter','1.21–26','2v','उमेति',
 'Kālidāsa recalls Dakṣa’s daughter before describing her new birth. Her family calls her Pārvatī. The poet hears a second name in her mother’s anxious attempt to stop her from practising austerity. The protest “U mā” becomes Umā.',
 'कालिदास नए जन्म से पहले दक्ष की पुत्री का स्मरण करते हैं। परिवार उसे पार्वती कहता है। तप से रोकती माँ के मुँह से निकले “उ मा” में कवि को उसका दूसरा नाम उमा सुनाई देता है। यह काव्य में नाम की व्याख्या है।'),
 poem('When beauty fails','5.1–4','11v','तपः',
 'After Kāma is burnt, Pārvatī questions the value of a beauty that has won her nothing. She decides to seek a different kind of beauty through tapas. Menā pleads that her daughter is too delicate for such a life.',
 'काम के दहन के बाद पार्वती उस रूप का मूल्य पूछती हैं जिससे उनका उद्देश्य पूरा नहीं हुआ। वे तप से दूसरे प्रकार का सौन्दर्य पाना चाहती हैं। मेना अपनी कोमल पुत्री को इतना कठोर जीवन चुनने से रोकती हैं।'),
 poem('Bark in place of silk','5 · early stanzas','12r','वल्कल',
 'She sets aside jewellery and changes her clothing. The poet lingers on bark, a rosary and the labour of tending young trees. The hands once occupied with ornaments now water the growing plants.',
 'वे आभूषण उतारकर वेश बदलती हैं। कवि वल्कल, जपमाला और छोटे पेड़ों की सेवा पर ठहरते हैं। जो हाथ पहले अलंकार सँभालते थे वे अब पौधों को जल देते हैं।'),
 poem('The visitor who questions her choice','5 · debate','15r','अलोकसामान्यमचिन्त्यहेतुकं',
 'An ascetic visitor has made fun of Śiva’s appearance. Pārvatī replies that the motives of extraordinary beings are hard to fathom. A person intent on the usual marks of prosperity cannot judge someone who has no need of them.',
 'एक ब्रह्मचारी अतिथि शिव के वेश का उपहास करता है। पार्वती उत्तर देती हैं कि असाधारण व्यक्तियों के आचरण का कारण समझना कठिन है। सांसारिक वैभव को ही मानने वाला उस व्यक्ति को कैसे परखेगा जिसे उसकी आवश्यकता नहीं है?'),
 poem('The visitor reveals himself','5 · closing stanzas','15v','अद्य प्रभृति',
 'As Pārvatī turns away, the visitor reveals himself as Śiva. The poem holds her for an instant mid-step. Śiva says her austerity has won him. The red closing line on the leaf marks the end of the canto.',
 'पार्वती मुड़कर जाने लगती हैं तो अतिथि स्वयं शिव के रूप में प्रकट होते हैं। कवि एक क्षण के लिए उनके उठे कदम को थाम लेते हैं। शिव कहते हैं कि उनके तप ने उन्हें जीत लिया। लाल पंक्ति पर सर्ग समाप्त होता है।'),
 poem('A request through a friend','6.1–4','15v','अथ विश्वात्मने गौरी',
 'Gaurī speaks through her friend. Her father should be asked for her hand. Śiva agrees and remembers the seven sages. This time the family is to be approached before the marriage.',
 'गौरी सखी के माध्यम से कहती हैं कि उनके पिता से उनका हाथ माँगा जाए। शिव सहमत होकर सप्तर्षियों का स्मरण करते हैं। विवाह के लिए पहले परिवार के पास जाने की बात होती है।'),
 poem('The wedding fire','7 · wedding rites','22v','ध्रुव',
 'The poem follows the couple around the ritual fire and turns to the fixed star shown to the bride. Asked to look at Dhruva, she answers softly that she has seen it. The next chapter returns to the prince who bears that name.',
 'कवि अग्नि की परिक्रमा के बाद वधू को ध्रुव दिखाए जाने का दृश्य रखते हैं। देखने को कहने पर पार्वती धीरे से कहती हैं कि उन्होंने देख लिया। अगले अध्याय में हम इसी नाम के राजकुमार की कथा पर लौटेंगे।')
 ],'The shared name makes a literary connection. The poem does not date the wedding against the life of Dhruva. We return to a different branch of Manu’s family.')
