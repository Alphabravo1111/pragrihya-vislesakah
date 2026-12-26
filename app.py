import streamlit as st
import textwrap
import os

st.set_page_config(page_title="प्रगृह्यविश्लेषकः", page_icon="📜", layout="wide")

NAVY = "#14263D"
TEAL = "#087E78"
GOLD = "#D8A84E"
CREAM = "#F7F4EC"

st.markdown(f"""
<style>
.stApp {{ background:{CREAM}; }}
[data-testid="stHeader"] {{ background:transparent; }}
.hero {{ background:{NAVY}; padding:2rem 2.2rem; border-radius:16px; color:white; margin-bottom:1rem; }}
.hero h1 {{ color:white; font-size:2.25rem; margin:0; }}
.hero h3 {{ color:{GOLD}; margin:.25rem 0 .5rem 0; }}
.hero p {{ color:#E2E9EF; margin:0; }}
.panel {{ background:white; border-left:5px solid {TEAL}; border-radius:10px; padding:1rem 1.2rem; margin:.5rem 0; }}
.sutra {{ color:{NAVY}; font-size:1.55rem; font-weight:700; }}
.small {{ color:#596779; font-size:.88rem; }}
div.stButton > button {{ background:{TEAL}; color:white; border:0; border-radius:8px; }}
</style>
""", unsafe_allow_html=True)

# Original Kāśikā passages are transcribed from the text supplied for this project.
# Explanations and prakriyā notes are learning aids, not replacements for the source.
SUTRAS = [
{
"number":"1.1.11","sutra":"ईदूदेद्द्विवचनं प्रगृह्यम्","topic":"ईकार, ऊकार, एकारान्त द्विवचनरूपाणि",
"kashika":"ईत् ऊत् एत् इत्येवमन्तं द्विवचनं शब्दरूपं प्रगृह्यसंज्ञं भवति। अग्नी इति। वायू इति। माले इति। पचेते इति। पचेथे इति। ईदूदेदिति किम्? वृक्षावत्र। प्लक्षावत्र। द्विवचनमिति किम्? कुमार्यत्र। किशोर्यत्र। तपरकरणमसंदेहार्थम् । प्रगृह्यप्रदेशाः — प्लुतप्रगृह्या अचि नित्यम् [६.१.१२५] इत्येवमादयः। ईदादीनां प्रगृह्यत्वे मणीवादीनां प्रतिषेधो वक्तव्यः। मणीवोष्ट्रस्य लम्बेते प्रियौ वत्सतरौ मम (महाभारत १२.१७७.१२)। दम्प॑तीव (ऋ० २.३९.२)। जम्पतीव। रोदसीव॥",
"sa":"ईकारः, ऊकारः अथवा एकारः अन्ते विद्यमानं द्विवचनशब्दरूपं प्रगृह्यसंज्ञां प्राप्नोति। अत्र केवलम् अन्त्यस्वरः पर्याप्तः न; द्विवचनत्वमपि आवश्यकम्। काशिकायां अग्नी, वायू, माले, पचेते, पचेथे इति उदाहरणानि दत्तानि।",
"en":"A dual word-form ending in ī, ū or e receives the designation Pragṛhya. The condition is not merely the final vowel: the form must also be dual. The Kāśikā gives अग्नी, वायू, माले, पचेते and पचेथे as examples, and supplies exclusions and a note about मणि-ādi forms.",
"ml":"ഈ, ഊ, ഏ എന്നീ നിർദ്ദിഷ്ട സ്വരങ്ങളിൽ അവസാനിക്കുന്ന ദ്വിവചന പദരൂപത്തിനാണ് പ്രഗൃഹ്യസഞ്ജ്ഞ ലഭിക്കുന്നത്. അവസാനത്തിൽ ഈ സ്വരങ്ങളിലൊന്ന് ഉണ്ടെന്ന കാര്യം മാത്രം മതിയല്ല; ആ രൂപം ദ്വിവചനമായിരിക്കണം. അഗ്നീ, വായൂ, മാലേ, പചേതേ, പചേഥേ എന്നിവ കാശികയിലെ ഉദാഹരണങ്ങളാണ്. ഇതിന് ബാധകമല്ലാത്ത രൂപങ്ങളും കാശിക വ്യക്തമാക്കുന്നു.",
"prakriya":"प्रक्रियायां प्रथमं रूपस्य द्विवचनत्वं तथा अन्त्यस्वरं परीक्षेत। ततः १.१.११ इत्यनेन प्रगृह्यसंज्ञा विधीयते। संज्ञाविधानं शब्दरूपस्य निर्माणात् पृथक् चरणम्। अत्र दत्तेषु उदाहरणेषु पूर्णधातु-प्रत्ययप्रक्रिया काशिकापाठेनैव सर्वत्र न निर्दिष्टा; अतः अप्रमाणितां प्रत्ययप्रक्रियां न कल्पयामः।",
"prakriya_en":"Analysis sequence: (1) establish the word-form and its grammatical number; (2) identify its final vowel; (3) if it is a dual form ending in the specified vowel, assign Pragṛhya-saṃjñā. This designation is a grammatical classification applied to a form, not by itself the derivation of that form. The supplied passage does not give the full affix-by-affix derivation of every example.",
"prakriya_ml":"പ്രക്രിയയിൽ ആദ്യം പദരൂപത്തിന്റെ ദ്വിവചനത്വം ഉറപ്പാക്കണം. തുടർന്ന് അതിന്റെ അന്ത്യസ്വരം പരിശോധിക്കണം. നിർദ്ദിഷ്ടമായ ഈ/ഊ/ഏ സ്വരങ്ങളിൽ അവസാനിക്കുന്ന ദ്വിവചനരൂപമാണെങ്കിൽ १.१.११ പ്രകാരം പ്രഗൃഹ്യസഞ്ജ്ഞ നൽകുന്നു. പദരൂപത്തിന്റെ നിർമ്മാണവും അതിന് ശേഷം നൽകുന്ന സഞ്ജ്ഞയും രണ്ടു വ്യത്യസ്ത ഘട്ടങ്ങളാണ്. കാശികയിൽ വ്യക്തമല്ലാത്ത പ്രത്യയപ്രക്രിയ നാം ഊഹിച്ച് ചേർക്കില്ല.",
"examples":"अग्नी · वायू · माले · पचेते · पचेथे","cautions":"वृक्षावत्र, प्लक्षावत्र इत्यत्र ईदूदेत्-अन्तत्वाभावः। कुमार्यत्र, किशोर्यत्र इत्यत्र द्विवचनत्वाभावः। तपरकरणमसंदेहार्थम् इति काशिकावचनम्। मणीवादीनां प्रतिषेधविषयः पृथक् परीक्ष्यः।",
"modern":"A rule-based classifier can encode two conditions: grammatical number = dual, and final segment = ī/ū/e. Surface spelling alone is insufficient; morphological information is needed."
},
{
"number":"1.1.12","sutra":"अदसो मात्","topic":"अदस्-शब्दस्य मकारसम्बद्धानि रूपाणि",
"kashika":"अदसः सम्बन्धी यो मकारस्तस्मात् पर ईदूदेतः प्रगृह्यसंज्ञा भवन्ति। अमी अत्र। अमी आसते। अमू अत्र। अमू आसाते। एकारस्य नास्त्युदाहरणम् । अदस इति किम् ? शम्यत्र। दाडिम्यत्र । मादिति किम् ? अमुकेऽत्र॥",
"sa":"अदस्-शब्दसम्बन्धिनः मकारात् परे वर्तमानाः ईकार-ऊकार-एकाराः प्रगृह्यसंज्ञकाः भवन्ति इति काशिकायाः व्याख्या।",
"en":"The Kāśikā explains this rule in relation to the m associated with अदस्: the specified ī/ū/e element occurring after that m receives Pragṛhya-saṃjñā. It gives अमी and अमू examples; it explicitly notes that an e-example is not available in the passage.",
"ml":"അദസ് എന്ന സർവ്വനാമവുമായി ബന്ധപ്പെട്ട മകാരത്തിന് ശേഷം വരുന്ന നിർദ്ദിഷ്ട ഈ/ഊ/ഏ രൂപങ്ങൾക്ക് പ്രഗൃഹ്യസഞ്ജ്ഞ ലഭിക്കുന്നതായി കാശിക വിശദീകരിക്കുന്നു. അമീ, അമൂ എന്നിവ ഉദാഹരണങ്ങളാണ്. ഏകാരം സംബന്ധിച്ച ഉദാഹരണം ലഭ്യമല്ലെന്നും കാശിക പറയുന്നു.",
"prakriya":"अत्र अदस्-शब्दसम्बन्धः तथा मकारस्य स्थानम् उभयं परीक्ष्यम्। केवलम् अमी/अमू इति दृश्यरूपं दृष्ट्वा सामान्यनियमः न स्थापनीयः। अदस्-सम्बन्धं निश्चित्य, मकारात् परत्वं परीक्ष्य, ततः संज्ञा विधेया।",
"prakriya_en":"The derivational check must establish that the form belongs to अदस् and that the relevant vowel stands after the m specified by the Kāśikā. Do not generalise this rule to every word containing म followed by ī or ū.",
"prakriya_ml":"ഇവിടെ രൂപം അദസ് എന്ന സർവ്വനാമവുമായി ബന്ധപ്പെട്ടതാണോ എന്നും നിർദ്ദിഷ്ട മകാരത്തിന് ശേഷമാണോ ഈ/ഊ/ഏ വരുന്നത് എന്നും പരിശോധിക്കണം. മകാരത്തിന് ശേഷം ഈ അല്ലെങ്കിൽ ഊ വരുന്ന എല്ലാ പദങ്ങൾക്കും ഈ നിയമം ബാധകമാണെന്ന് പൊതുവാക്കരുത്.",
"examples":"अमी अत्र · अमी आसते · अमू अत्र · अमू आसाते","cautions":"एकारस्य नास्त्युदाहरणम् इति കാശിക स्पष्टമായി പറയുന്നു. शम्यत्र, दाडिम्यत्र इति अदस्-सम्बन्धाभावस्य दृष्टान्तौ; अमुकेऽत्र इति मकारसम्बन्धस्य परीक्षणम्।",
"modern":"This is a lexically restricted rule: the system must know the word class/lexeme (अदस्), not just inspect adjacent characters."
},
{
"number":"1.1.13","sutra":"शे","topic":"छन्दसि सुपामादेशः शि",
"kashika":"शे इत्येतत् प्रगृह्यसंज्ञं भवति। किमिदं शे इति ? सुपामादेशश्छन्दसि [७.१.३९]। न यु॒ष्मे वा॑जबन्धवः (ऋ० ८.६८.१९)। अ॒स्मे इ॑न्द्राबृहस्पती (ऋ० ४.४९.४)। युष्मे इति (ऋ० पादपाठः)। अस्मे इति (ऋ० पादपाठः)। त्वे रायः॒ (तै० सं० ३२.५.२), मे रायः॒ (वाज० सं० ४.२२)। त्वे इति (तै० सं० पदपाठः) । मे इति (वाज० सं० पदपाठः) । छान्दसमेतदेवैकमुदाहरणम् अ॒स्मे इ॑न्द्राबृहस्पती (ऋ० ४.४९.४) इति। तत्र तथा पाठात्। इतरत्तु लौकिकमनुकरणम् । युष्मे इति। अस्मे इति। त्वे इति। मे इति॥",
"sa":"शि इति छन्दसि सुपां स्थाने विधीयमानः आदेशः। सः प्रगृह्यसंज्ञकः भवति। काशिका वैदिकपाठस्य तथा लौकिकानुकरणस्य भेदमपि दर्शयति।",
"en":"The Kāśikā identifies शे with शि, the substitute for सुप् endings in the Vedic domain under 7.1.39, and says it receives Pragṛhya-saṃjñā. It distinguishes the cited Vedic reading from other forms presented as ordinary imitation.",
"ml":"ഛന്ദസ്സിൽ സുബന്തപ്രത്യയങ്ങൾക്ക് പകരമായി വരുന്ന ശി എന്ന ആദേശത്തെയാണ് കാശിക ഇവിടെ വിശദീകരിക്കുന്നത്. അതിന് പ്രഗൃഹ്യസഞ്ജ്ഞ ലഭിക്കുന്നു. യഥാർത്ഥ വൈദികപാഠവും അതിനെ അനുകരിച്ചുള്ള ലൗകികപ്രയോഗവും തമ്മിലുള്ള വ്യത്യാസവും കാശിക ചൂണ്ടിക്കാണിക്കുന്നു.",
"prakriya":"काशिकायां शे इत्यस्य व्याख्या ७.१.३९ इत्यनेन सम्बद्धा। अतः प्रक्रियायां सुप्-प्रत्ययस्य छन्दसि आदेशः इति पूर्वसन्दर्भः आवश्यकः। ततः शि-रूपस्य प्रगृह्यसंज्ञा विचार्यते। वैदिकपाठः पदपाठः च यथास्रोतं पृथक् दर्शनीयौ।",
"prakriya_en":"The relevant background operation is the Vedic substitution described at 7.1.39. The app should show that context first, then the Pragṛhya designation of the resulting śi-form. Preserve the Kāśikā's distinction between the Vedic citation and imitative/laukika examples.",
"prakriya_ml":"ഇവിടെ ആദ്യം ७.१.३९-ൽ പറയുന്ന ഛന്ദസ്സിലെ സുബ്-പ്രത്യയത്തിന്റെ ആദേശം മനസ്സിലാക്കണം. അതിനുശേഷമാണ് ശി രൂപത്തിന് പ്രഗൃഹ്യസഞ്ജ്ഞ നൽകുന്നത്. വൈദിക മന്ത്രപാഠവും പദപാഠവും ലൗകികമായ അനുകരണപ്രയോഗങ്ങളും വേർതിരിച്ച് കാണിക്കണം.",
"examples":"युष्मे · अस्मे · त्वे · मे","cautions":"काशिका अस्मे इन्द्राबृहस्पती इत्येतदेव छान्दसम् उदाहरणम् इति विशेषेण वदति; अन्येषां लौकिकानुकरणत्वं निर्दिशति।",
"modern":"This illustrates a morphologically conditioned, register-sensitive rule: the same-looking forms may have different status depending on Vedic textual context."
},
{
"number":"1.1.14","sutra":"निपात एकाजनाङ्","topic":"एकाच् निपाताः; आङ्-निषेधः",
"kashika":"एकश्चासावच्चेत्येकाच् । निपातो य एकाच् आङ्वर्जितःस प्रगृह्यसंज्ञो भवति। अ अपेहि। इ इन्द्रं पश्य। उ उत्तिष्ठ। आ एवं नु मन्यसे (म० भा० [१.१.१४]) । आ एवं किल तत् (म० भा० [१.१.१४])। निपात इति किम् ? चकारात्र। जहारात्र। एकाजिति किम्? प्राग्नये॒ वाच॑मीरय (ऋ० १०.१८७.१)। अनाङिति किम्? आ उदकान्तात् ओदकान्तात् । ईषदर्थे क्रियायोगे मर्यादाभिविधौ च यः। एतमातं ङितं विद्याद्वाक्यस्मरणयोरङित्॥ (म० भा० [१.१.१४])",
"sa":"एकः अच् यस्मिन् सः एकाच्। आङ्-शब्दं वर्जयित्वा एकाच् निपातः प्रगृह्यसंज्ञकः भवति।",
"en":"A nipāta consisting of one vowel (एकाच्), excluding आङ्, receives Pragṛhya-saṃjñā. The Kāśikā supplies examples and separately tests the conditions ‘nipāta’, ‘one vowel’ and ‘not आङ्’. It also quotes a Mahābhāṣya verse concerning the interpretation of आङ्.",
"ml":"ഒരേയൊരു അച്ച് (സ്വരം) മാത്രമുള്ള നിപാതത്തിന്, ആങ് ഒഴിവാക്കി, പ്രഗൃഹ്യസഞ്ജ്ഞ ലഭിക്കുന്നു. ഇത് നിപാതമായിരിക്കണം, ഏകാച് ആയിരിക്കണം, ആങ് ആയിരിക്കരുത് എന്നീ നിബന്ധനകൾ കാശിക ഉദാഹരണങ്ങളിലൂടെ പരിശോധിക്കുന്നു. ആങിന്റെ അർത്ഥവ്യവസ്ഥയെക്കുറിച്ച് മഹാഭാഷ്യത്തിലെ ഒരു കാരികയും ഉദ്ധരിക്കുന്നു.",
"prakriya":"अत्र त्रयः परीक्षणबिन्दवः—(१) निपातत्वम्, (२) एकाच्त्वम्, (३) आङ्-रूपस्य वर्जनम्। एतेषु सर्वेषु सिद्धेषु प्रगृह्यसंज्ञा। एकस्वरयुक्तं प्रत्येकं पदं निपातः न भवति; अतः शब्दवर्गज्ञानम् आवश्यकम्।",
"prakriya_en":"Apply three tests: (1) is the item a nipāta? (2) does it contain one vowel (एकाच्)? (3) is it excluded as आङ्? Only after all conditions are checked should the designation be assigned.",
"prakriya_ml":"മൂന്ന് കാര്യങ്ങൾ പരിശോധിക്കണം: (1) അത് നിപാതമാണോ? (2) അതിൽ ഒരു സ്വരം മാത്രമാണോ? (3) അത് ഒഴിവാക്കപ്പെട്ട ആങ് ആണോ? ഈ പരിശോധനകൾ പൂർത്തിയാക്കിയ ശേഷമേ പ്രഗൃഹ്യസഞ്ജ്ഞ നൽകാവൂ. ഒരു സ്വരം മാത്രമുള്ള എല്ലാ പദങ്ങളും നിപാതങ്ങളാണെന്ന് കരുതരുത്.",
"examples":"अ अपेहि · इ इन्द्रं पश्य · उ उत्तिष्ठ","cautions":"चकारात्र, जहारात्र इत्यत्र निपातत्वाभावः; प्राग्नये इत्यत्र एकाच्त्वाभावः; आ उदकान्तात् इत्यत्र आङ्-सम्बन्धः। महाभाष्यकारिकां मूलपाठेन सह पृथक् दर्शयेत्।",
"modern":"A multi-condition rule involving lexical category, phonological shape and an explicit lexical exclusion. This is well suited to explainable rule-based NLP."
},
{
"number":"1.1.15","sutra":"ओत्","topic":"ओदन्त निपाताः",
"kashika":"निपात इति वर्तते। तस्यौकारेण तदन्तविधिः। ओदन्तो यो निपातः स प्रगृह्यसंज्ञो भवति । आहो इति। उताहो इति॥",
"sa":"निपातः इति पूर्वसूत्रात् अनुवर्तते। ओकारान्तः निपातः प्रगृह्यसंज्ञकः भवति।",
"en":"The term निपात continues from the preceding sūtra. A nipāta ending in ओ receives Pragṛhya-saṃjñā. The Kāśikā gives आहो and उताहो.",
"ml":"മുൻസൂത്രത്തിൽ നിന്നുള്ള നിപാതം എന്ന പദം ഇവിടെ അനുവര്ത്തിക്കുന്നു. ഓകാരത്തിൽ അവസാനിക്കുന്ന നിപാതത്തിന് പ്രഗൃഹ്യസഞ്ജ്ഞ ലഭിക്കുന്നു. ആഹോ, ഉതാഹോ എന്നിവ കാശികയിലെ ഉദാഹരണങ്ങളാണ്.",
"prakriya":"पूर्वसूत्रात् निपात इत्यनुवृत्तिः स्वीक्रियते। ततः ओकारान्तत्वं परीक्ष्यते। अतः ओकारेण अन्तं सर्वं पदं न, किन्तु निपात एव अनेन नियमेन गृह्यते।",
"prakriya_en":"Carry forward the category nipāta from 1.1.14. Then test whether the nipāta ends in ओ. The rule does not classify every word ending in ओ; the inherited lexical category remains essential.",
"prakriya_ml":"१.१.१४-ൽ നിന്നുള്ള നിപാതം എന്ന നിബന്ധന ഇവിടെ തുടരുന്നു. തുടർന്ന് പദം ഓകാരത്തിൽ അവസാനിക്കുന്നുണ്ടോ എന്ന് പരിശോധിക്കുന്നു. ഓയിൽ അവസാനിക്കുന്ന എല്ലാ പദങ്ങൾക്കും അല്ല, നിപാതങ്ങൾക്കാണ് ഈ നിയമം.",
"examples":"आहो · उताहो","cautions":"काशिका स्पष्टतया निपात इत्यनुवृत्तिं निर्दिशति; अनुवृत्तिं विना नियमस्य क्षेत्रं अतिविस्तृतं भवेत्।",
"modern":"An example of rule inheritance/context propagation: the current rule depends on a category introduced in the preceding rule."
},
{
"number":"1.1.16","sutra":"सम्बुद्धौ शाकल्यस्येतावनार्षे","topic":"सम्बोधन, शाकल्यमतम्, इति-परसन्दर्भः",
"kashika":"ओदिति वर्तते । संबुद्धिनिमित्तो य ओकारः स शाकल्यस्याचार्यस्य मतेन प्रगृह्यसंज्ञो भवति, इति शब्देऽनार्षेऽवैदिके परतः। वायो इति, वायविति (ऋ० ४.४६.१)। भानो इति, भानविति। संबुद्धाविति किम् ? गवित्ययमाह। अत्रानुकार्यानुकरणयोर्भेदस्याविवक्षितत्वादसत्यर्थवत्त्वे विभक्तिर्न भवति। शाकल्यग्रहणं विभाषार्थम् । इताविति किम् ? वायोऽत्र। अनार्ष इति किम्? एता गा ब्रह्मबन्ध इत्यब्रवीत् (काठ०सं० १०.६)॥",
"sa":"ओकारः यदि सम्बुद्धिनिमित्तः, तर्हि शाकल्याचार्यस्य मतेन, अनार्षे अवैदिके इति-शब्दे परतः प्रगृह्यसंज्ञकः भवति।",
"en":"The inherited ओत् condition is narrowed: an ओ caused by the vocative is Pragṛhya according to Śākalya, before the non-Vedic/non-ṛṣi use of the word इति. The Kāśikā explains the limits through examples and counterexamples; Śākalya's mention indicates an option.",
"ml":"മുൻസൂത്രത്തിലെ ഓകാരാന്ത നിപാതസംബന്ധമായ നിബന്ധന ഇവിടെ കൂടുതൽ പരിമിതമാകുന്നു. സംബോധനപ്രയോഗം മൂലം വന്ന ഓകാരത്തിന്, ശാകല്യാചാര്യന്റെ മതപ്രകാരം, അനാർഷമായ (വൈദികമല്ലാത്ത) ഇതി എന്ന പദത്തിന് മുമ്പ് പ്രഗൃഹ്യസഞ്ജ്ഞ ലഭിക്കുന്നു. ഉദാഹരണങ്ങളും പ്രത്യുദാഹരണങ്ങളും വഴി കാശിക പരിധി വ്യക്തമാക്കുന്നു.",
"prakriya":"अत्र पूर्वसूत्रस्य ओत्-अनुवृत्तिः, सम्बुद्धिनिमित्तता, शाकल्याचार्यस्य विकल्पः, इतिशब्दस्य अनार्षत्वं च परीक्ष्यते। वायो इति सम्बोधनरूपस्य सन्दर्भः तथा वायविति इत्यादि पाठभेदः यथास्रोतं दर्शनीयः।",
"prakriya_en":"Check the inherited ओ condition, vocative motivation, Śākalya's optional view, and the following इति being non-Vedic. The Kāśikā's cited variants should be displayed as source readings, not silently normalised.",
"prakriya_ml":"ഇവിടെ മുൻസൂത്രത്തിലെ ഓകാരനിബന്ധനയും, സംബോധനസംബന്ധവും, ശാകല്യന്റെ ഐച്ഛികമതവും, തുടർന്ന് വരുന്ന ഇതി വൈദികമല്ലാത്ത പ്രയോഗമാണോ എന്നും പരിശോധിക്കണം. കാശികയിൽ നൽകിയ പാഠഭേദങ്ങൾ അതേപടി സൂക്ഷിക്കണം.",
"examples":"वायो इति · भानो इति","cautions":"गवित्ययमाह इति सम्बुद्ध्यभावस्य परीक्षणम्; वायोऽत्र इति इत्-परत्वाभावस्य परीक्षणम्; काठकसंहितायाः उदाहरणम् अनार्षशर्तेः परीक्षणम्।",
"modern":"A context-sensitive phonological rule: the status depends on morphological function (vocative), speaker/tradition (Śākalya), and following textual environment."
},
{
"number":"1.1.17","sutra":"उञः","topic":"उञ्-निपातः तथा इति-परत्वम्",
"kashika":"शाकल्यस्येतावनार्ष इति वर्तते। उञः प्रगृह्यसंज्ञा भवति इतौ शाकल्यस्याचार्यस्य मतेन। शाकल्यस्येति विभाषार्थम् । उ इति। विति॥",
"sa":"शाकल्यस्येतावनार्षे इति पूर्वसूत्रात् अनुवर्तते। उञः इतिशब्दे परतः शाकल्याचार्यस्य मतेन प्रगृह्यसंज्ञा भवति; शाकल्यग्रहणं विकल्पं सूचयति।",
"en":"The Kāśikā carries forward the conditions from 1.1.16. The particle उञ् receives Pragṛhya-saṃjñā before इति according to Śākalya; the mention of Śākalya indicates optionality. The forms उ इति and विति are cited.",
"ml":"१.१.१६-ലെ ശാകല്യൻ, ഇതി-പരത്വം, അനാർഷസന്ദർഭം എന്നീ നിബന്ധനകൾ ഇവിടെ തുടരുന്നു. ഉഞ് എന്ന നിപാതത്തിന് ഇതി എന്ന പദത്തിന് മുമ്പ് ശാകല്യന്റെ മതപ്രകാരം പ്രഗൃഹ്യസഞ്ജ്ഞ ലഭിക്കുന്നു. ശാകല്യഗ്രഹണം ഐച്ഛികതയെ സൂചിപ്പിക്കുന്നു.",
"prakriya":"अत्र १.१.१६-सूत्रात् शाकल्यस्य, इतौ, अनार्षे इत्यादीनाम् अनुवृत्तिः काशिकया स्पष्टा। अतः उञ् इति निपातं ज्ञात्वा, परतः इतिशब्दः तथा अनार्षसन्दर्भः इति शर्ताः परीक्ष्यन्ते।",
"prakriya_en":"This rule cannot be implemented in isolation. Carry forward the conditions explicitly stated by the Kāśikā from 1.1.16, then test for the particle उञ् and the following इति context.",
"prakriya_ml":"ഈ സൂത്രം ഒറ്റയ്ക്ക് പ്രയോഗിക്കാനാവില്ല. १.१.१६-ൽ നിന്ന് അനുവര്ത്തിക്കുന്ന നിബന്ധനകൾ ആദ്യം സ്വീകരിക്കണം. തുടർന്ന് ഉഞ് എന്ന നിപാതവും അതിന് പിന്നാലെയുള്ള ഇതി-സന്ദർഭവും പരിശോധിക്കണം.",
"examples":"उ इति · विति","cautions":"शाकल्यस्येति विभाषार्थम् इति काशिकावचनम्। अनुवृत्तिशर्ताः ഇല്ലാതെ ലളിതമായ character matching മാത്രം മതിയാകില്ല.",
"modern":"This demonstrates inherited constraints across consecutive rules, comparable to context propagation in a rule engine."
},
{
"number":"1.1.18","sutra":"ऊँ","topic":"उञ्-स्थाने ऊँ-आदेशः",
"kashika":"उञ इति वर्तते। उञ इतावनार्षे ऊँ इत्ययमादेशो भवति दीर्घोऽनुनासिकश्च शाकल्यस्य मतेन प्रगृह्यसंज्ञकश्च। शाकल्यस्य ग्रहणं विभाषार्थमिहाप्यनुवर्तते, तेन त्रीणि रूपाणि भवन्ति। उ इति। विति। ऊँ इति॥",
"sa":"उञ् इत्यस्य इतिशब्दे अनार्षे परतः ऊँ इति दीर्घानुनासिकः आदेशः शाकल्याचार्यस्य मतेन भवति; स च प्रगृह्यसंज्ञकः।",
"en":"In the stated non-Vedic इति context, उञ् may be replaced by ऊँ, a long nasalised form, according to Śākalya; that form is also Pragṛhya. Since Śākalya's optionality continues, the Kāśikā recognises three forms: उ, वि/वि as transmitted in the passage, and ऊँ. The exact reading of the middle form should be checked against the edition.",
"ml":"അനാർഷമായ ഇതി-സന്ദർഭത്തിൽ ഉഞിന് പകരം ദീർഘവും അനുനാസികവുമായ ഊँ എന്ന ആദേശം ശാകല്യന്റെ മതപ്രകാരം വരാം. ആ രൂപത്തിനും പ്രഗൃഹ്യസഞ്ജ്ഞ ലഭിക്കുന്നു. ഐച്ഛികത തുടരുന്നതിനാൽ കാശിക മൂന്ന് രൂപങ്ങൾ പറയുന്നു. നടുവിലുള്ള രൂപത്തിന്റെ പാഠം മൂലപതിപ്പുമായി പരിശോധിക്കണം.",
"prakriya":"उञ् इत्यस्य स्थाने ऊँ-आदेशः इति प्रक्रिया। आदेशस्य गुणाः—दीर्घत्वम्, अनुनासिकत्वम्। ततः प्रगृह्यसंज्ञा। विकल्पेन अन्यानि रूपाणि अपि भवन्तीति काशिका वदति।",
"prakriya_en":"The process described is substitution: उञ् → ऊँ under the inherited context. The substitute is characterised as long and nasalised, and receives Pragṛhya-saṃjñā. The optional alternatives must also be represented.",
"prakriya_ml":"ഇവിടെ ഉഞിന് പകരം ഊँ എന്ന ആദേശം വരുന്നതാണ് പ്രക്രിയ. ആദേശത്തിന് ദീർഘത്വവും അനുനാസികത്വവും ഉണ്ട്. തുടർന്ന് പ്രഗൃഹ്യസഞ്ജ്ഞ നൽകുന്നു. ഐച്ഛികമായ മറ്റു രൂപങ്ങളും കാശിക അംഗീകരിക്കുന്നു.",
"examples":"उ इति · (पाठसन्दिग्धं रूपम्) · ऊँ इति","cautions":"आपके भेजे हुए पाठ में मध्यरूपं 'वि' इति दृश्यते; इसे बिना मूल संस्करण से मिलाए संशोधित नहीं किया गया है। शाकल्यस्य विकल्पः अत्रापि अनुवर्तते।",
"modern":"A morphophonological substitution rule with feature changes (length and nasality), plus optional variants."
},
{
"number":"1.1.19","sutra":"ईदूतौ च सप्तम्यर्थे","topic":"सप्तम्यर्थे ईदन्त/ऊदन्त रूपाणि",
"kashika":"शाकल्यस्येतावनार्षे इति निवृत्तम् । ईदन्तमूदन्तं च शब्दरूपं सप्तम्यर्थे वर्तमानं प्रगृह्यसंज्ञं भवति। अध्यस्यां मामकी तनू (पै०सं० १.६.८)। मामक्यां तन्वामिति प्राप्ते। मामक्याम् , मामकी इति। तन्वाम् ,तनू इति। सोमो॑ गौ॒री अधि॑ श्रि॒तः (ऋ० ९.१२.३)। ईदूताविति किम् ? प्रि॒यः सूर्ये॑ प्रि॒यो अ॒ग्ना भ॑वाति (ऋ० ५.३७.५)। अग्निशब्दात् परस्याः सप्तम्याः डादेशः। सप्तमीग्रहणं किम् ? धीती (ऋ० १.१६४.८), मती (ऋ० १.१६४.९), सुष्टुती (ऋ० २.३२.४) । धीत्या मत्या (ऋ० ५.५८.५) सुष्टुत्या इति प्राप्ते। अर्थग्रहणं किम् ? वाप्यश्वः। नद्यातिः। तपरकरणमसन्देहार्थम् । ईदूतौ सप्तमीत्येव लुप्तेऽर्थग्रहणाद् भवेत् । पूर्वस्य चेत्सवर्णोऽसावाडाम्भावः प्रसज्यते॥ १॥ वचनाद् यत्र दीर्घत्वं तत्रापि सरसी यदि। ज्ञापकं स्यात्तदन्तत्वे मा वा पूर्वपदस्य भूत्॥ २॥",
"sa":"शाकल्यस्येतावनार्षे इति पूर्वसन्दर्भः अत्र निवर्तते। ईकारान्तं वा ऊकारान्तं शब्दरूपं यदि सप्तम्यर्थे प्रयुज्यते, तर्हि प्रगृह्यसंज्ञकं भवति। काशिका उदाहरणैः, निषेधैः, वार्तिकरूपेण उद्धृतैः श्लोकैः च नियमस्य सीमां दर्शयति।",
"en":"The conditions inherited from 1.1.16–1.1.18 are stated to cease here. A word-form ending in ī or ū and used in the locative sense receives Pragṛhya-saṃjñā. The Kāśikā provides Vedic examples, exclusions, and two quoted kārikās discussing the scope of the rule and its technical wording.",
"ml":"१.१.१६ മുതൽ १.१.१८ വരെ ഉണ്ടായിരുന്ന ശാകല്യൻ, ഇതി, അനാർഷം എന്നീ നിബന്ധനകൾ ഇവിടെ അവസാനിക്കുന്നു. ഈകാരത്തിലോ ഊകാരത്തിലോ അവസാനിക്കുന്ന പദരൂപം സപ്തമ്യർത്ഥത്തിൽ ഉപയോഗിക്കുമ്പോൾ പ്രഗൃഹ്യസഞ്ജ്ഞ ലഭിക്കുന്നു. ഉദാഹരണങ്ങൾ, ഒഴിവാക്കലുകൾ, രണ്ട് കാരികകൾ എന്നിവയിലൂടെ കാശിക നിയമത്തിന്റെ പരിധി വിശദീകരിക്കുന്നു.",
"prakriya":"अत्र सप्तम्यर्थः मुख्यः। केवलं ई/ऊ-अन्तत्वं न पर्याप्तम्। रूपस्य सप्तम्यर्थकत्वं परीक्ष्यते। काशिका मामक्याः → मामकी, तन्वाम् → तनू इति प्राप्तरूपविचारं दर्शयति। अग्निशब्दात् परस्याः सप्तम्याः डादेशः इत्यपि पृथक् निर्दिशति।",
"prakriya_en":"The key condition is locative meaning, not merely the ending. The passage discusses expected forms such as मामक्याम् and तन्वाम् and the forms मामकी and तनू in the cited context. It also separately notes the ड substitution for the locative after अग्नि. The quoted kārikās require their own grammatical commentary before encoding.",
"prakriya_ml":"ഇവിടെ പ്രധാന നിബന്ധന സപ്തമ്യർത്ഥമാണ്. ഈ/ഊ-യിൽ അവസാനിക്കുന്നു എന്നത് മാത്രം മതിയല്ല. രൂപം സപ്തമ്യർത്ഥത്തിൽ ഉപയോഗിക്കുന്നുണ്ടോ എന്ന് പരിശോധിക്കണം. മാമക്യാം → മാമകീ, തന്വാം → തനൂ എന്നീ രൂപവിചാരങ്ങൾ കാശിക നൽകുന്നു. അഗ്നി എന്ന പദത്തിന് ശേഷമുള്ള സപ്തമിയുടെ ഡ്-ആദേശവും വേറിട്ട് പരാമർശിക്കുന്നു.",
"examples":"मामकी · तनू · गौरी (उद्धृत वैदिक सन्दर्भे)","cautions":"धीती, मती, सुष्टुती इत्यादीनां उदाहरणानि सप्तमीग्रहणस्य प्रयोजनं दर्शयन्ति। वाप्यश्वः, नद्यातिः इत्यादि अर्थग्रहणस्य प्रयोजनं परीक्षयन्ति। अन्तिमयोः कारिकयोः विस्तृतव्याख्या पृथक् अपेक्षिता।",
"modern":"A semantically conditioned morphological rule: the system must represent locative function/meaning, not rely only on surface phonology."
}
]

# Explicit, source-grounded prakriya sequences. These show rule application/classification,
# not invented full stem-and-affix derivations where the Kāśikā does not provide them.
PRAKRIYA_STEPS = {
    "1.1.11": [
        ("१. रूपपरीक्षा | Identify the form", "दत्तं शब्दरूपं गृह्यते।", "Take the cited form as the input.", "നൽകിയിരിക്കുന്ന പദരൂപം ആദ്യം സ്വീകരിക്കുക."),
        ("२. वचनपरीक्षा | Check number", "रूपं द्विवचनम् अस्ति वा इति परीक्ष्यते।", "Confirm that the form is dual; a merely similar final vowel is not enough.", "രൂപം ദ്വിവചനമാണോ എന്ന് ഉറപ്പാക്കുക; അന്ത്യസ്വരം മാത്രം മതിയല്ല."),
        ("३. अन्त्यस्वरपरीक्षा | Check ending", "अन्ते ईत्, ऊत् अथवा एत् अस्ति वा इति पश्येत्।", "Check whether the form ends in ī, ū or e.", "അവസാനത്തിൽ ഈ, ഊ, ഏ എന്നിവയിൽ ഒന്നുണ്ടോ എന്ന് പരിശോധിക്കുക."),
        ("४. संज्ञाविधानम् | Assign the designation", "द्विवचनत्वे तथा निर्दिष्टस्वरान्तत्वे सत्यां प्रगृह्यसंज्ञा भवति।", "If both conditions are met, assign Pragṛhya-saṃjñā. This classifies the form; it does not derive its stem and ending.", "രണ്ട് നിബന്ധനകളും ശരിയെങ്കിൽ പ്രഗൃഹ്യസഞ്ജ്ഞ നൽകുക. ഇത് രൂപത്തെ വർഗ്ഗീകരിക്കുന്നതാണ്; ധാതു-പ്രത്യയങ്ങളാൽ രൂപം നിർമ്മിക്കുന്നതല്ല."),
        ("५. प्रतिदृष्टान्तपरीक्षा | Test exclusions", "वृक्षावत्र इत्यादि ईदूदेत्-अन्तत्वाभावात्, कुमार्यत्र इत्यादि द्विवचनाभावात् न गृह्यन्ते।", "Compare the Kāśikā's exclusions: वृक्षावत्र lacks the specified ending; कुमार्यत्र is not dual.", "കാശികയിലെ ഒഴിവാക്കലുകളുമായി താരതമ്യം ചെയ്യുക: वृक्षावत्र-ൽ നിർദ്ദിഷ്ട അന്ത്യസ്വരമില്ല; कुमार्यत्र ദ്വിവചനമല്ല.")
    ],
    "1.1.12": [
        ("१. शब्दसम्बन्धः | Identify the lexeme", "रूपम् अदस्-शब्दसम्बद्धम् अस्ति वा इति निश्चित्यते।", "Establish that the form belongs to or is associated with अदस्.", "രൂപം അദസ് എന്ന സർവ്വനാമവുമായി ബന്ധപ്പെട്ടതാണെന്ന് ഉറപ്പാക്കുക."),
        ("२. मकारनिर्णयः | Locate the m", "काशिकाव्याख्यायां निर्दिष्टः अदस्-सम्बन्धी मकारः परीक्ष्यते।", "Identify the m referred to in the Kāśikā's explanation.", "കാശിക വിശദീകരിക്കുന്ന അദസ്-ബന്ധമുള്ള മകാരം തിരിച്ചറിയുക."),
        ("३. परत्वपरीक्षा | Check what follows", "तस्मात् मकारात् परम् ईदूदेत् अस्ति वा इति पश्येत्।", "Check whether the relevant ī/ū/e element occurs after that m.", "ആ മകാരത്തിന് ശേഷം നിർദ്ദിഷ്ട ഈ/ഊ/ഏ രൂപമുണ്ടോ എന്ന് പരിശോധിക്കുക."),
        ("४. संज्ञा | Apply the rule", "सम्बन्धः, मकारः, परत्वं च सिद्धे प्रगृह्यसंज्ञा विधीयते।", "Only when the lexical relation and positional condition are met, assign Pragṛhya-saṃjñā.", "പദബന്ധവും സ്ഥാനനിബന്ധനയും ശരിയായാൽ മാത്രം പ്രഗൃഹ്യസഞ്ജ്ഞ നൽകുക."),
        ("५. पाठसीमा | Respect the source", "अमी, अमू इति उदाहरणे; एकारस्य उदाहरणं नास्तीति काशिका।", "The passage gives अमी and अमू; it says no e-example is available. Do not invent one.", "അമീ, അമൂ എന്നിവയാണ് ഉദാഹരണങ്ങൾ. ഏകാരത്തിന് ഉദാഹരണമില്ലെന്ന് കാശിക പറയുന്നു; പുതിയത് ഊഹിച്ച് ചേർക്കരുത്.")
    ],
    "1.1.13": [
        ("१. छान्दससन्दर्भः | Establish Vedic context", "७.१.३९ इत्यस्य सुपामादेशः छन्दसि इति पूर्वसन्दर्भः स्वीक्रियते।", "Start from the Vedic substitution context cited as 7.1.39.", "७.१.३९-ൽ പറയുന്ന ഛന്ദസ്സിലെ സുബ്-ആദേശസന്ദർഭം ആദ്യം സ്വീകരിക്കുക."),
        ("२. आदेशरूपम् | Identify the substitute", "काशिकया शे इत्यस्य शि-रूपेण व्याख्या क्रियते।", "The Kāśikā explains शे as the śi substitute in this context.", "ഈ സന്ദർഭത്തിലെ ശേ എന്നതിനെ ശി ആദേശമായി കാശിക വിശദീകരിക്കുന്നു."),
        ("३. संज्ञा | Assign Pragṛhya", "एतत् शि-रूपं प्रगृह्यसंज्ञं भवति।", "The resulting śi-form receives Pragṛhya-saṃjñā.", "ഫലമായ ശി രൂപത്തിന് പ്രഗൃഹ്യസഞ്ജ്ഞ ലഭിക്കുന്നു."),
        ("४. पाठभेदविवेकः | Separate textual status", "अस्मे इन्द्राबृहस्पती इति छान्दसमुदाहरणम्; अन्यानि लौकिकानुकरणानि इति काशिका।", "Keep the Vedic citation distinct from forms the Kāśikā calls ordinary imitation.", "വൈദിക ഉദാഹരണത്തെ കാശിക ലൗകികാനുകരണം എന്ന് പറയുന്ന മറ്റു രൂപങ്ങളിൽ നിന്ന് വേർതിരിക്കുക.")
    ],
    "1.1.14": [
        ("१. निपातत्वम् | Check part of speech", "प्रथमं पदं निपातः अस्ति वा इति परीक्ष्यते।", "First establish that the item is a nipāta/indeclinable particle.", "ആദ്യം അത് നിപാതമാണോ എന്ന് പരിശോധിക്കുക."),
        ("२. एकाच्त्वम् | Count vowels", "तस्मिन् एकः अच् एव अस्ति वा इति पश्येत्।", "Check that it is एकाच्: it contains one vowel.", "അതിൽ ഒരേയൊരു അച്ച് (സ്വരം) മാത്രമാണോ എന്ന് പരിശോധിക്കുക."),
        ("३. आङ्-वर्जनम् | Apply the exclusion", "आङ्-रूपं न भवेत्।", "Exclude आङ्, as required by the sūtra.", "സൂത്രപ്രകാരം ആങ് ഒഴിവാക്കണം."),
        ("४. संज्ञा | Assign the designation", "निपातत्वे, एकाच्त्वे, अनाङ्त्वे च प्रगृह्यसंज्ञा।", "Assign Pragṛhya-saṃjñā only when all three tests pass.", "മൂന്ന് പരിശോധനകളും ശരിയായാൽ മാത്രം പ്രഗൃഹ്യസഞ്ജ്ഞ നൽകുക."),
        ("५. निषेधपरीक्षा | Check counterexamples", "चकारात्र इत्यादि निपातत्वाभावात्; प्राग्नये इत्यादि एकाच्त्वाभावात् न गृह्यते।", "Use the Kāśikā's counterexamples to test the nipāta and one-vowel conditions.", "നിപാതത്വവും ഏകാച്ത്വവും പരിശോധിക്കാൻ കാശികയിലെ പ്രതിദൃഷ്ടാന്തങ്ങൾ ഉപയോഗിക്കുക.")
    ],
    "1.1.15": [
        ("१. अनुवृत्तिः | Carry forward the context", "पूर्वसूत्रात् निपात इति वर्तते।", "Carry forward the condition that the item is a nipāta.", "മുൻസൂത്രത്തിൽ നിന്നുള്ള നിപാതം എന്ന നിബന്ധന ഇവിടെ തുടരുന്നു."),
        ("२. ओकारान्तता | Check the ending", "ओकारेण तदन्तविधिः; ओदन्तो निपातः परीक्ष्यते।", "Apply the o-ending condition to the nipāta.", "നിപാതത്തിന്റെ അവസാനം ഓകാരമാണോ എന്ന് പരിശോധിക്കുക."),
        ("३. संज्ञा | Assign Pragṛhya", "ओदन्तस्य निपातस्य प्रगृह्यसंज्ञा भवति।", "An o-ending nipāta receives Pragṛhya-saṃjñā.", "ഓകാരാന്തമായ നിപാതത്തിന് പ്രഗൃഹ്യസഞ്ജ്ഞ ലഭിക്കുന്നു."),
        ("४. उदाहरणे | Check examples", "आहो, उताहो इति काशिकोदाहरणे।", "The Kāśikā gives आहो and उताहो.", "കാശിക ആഹോ, ഉതാഹോ എന്നീ ഉദാഹരണങ്ങൾ നൽകുന്നു.")
    ],
    "1.1.16": [
        ("१. सम्बोधनम् | Identify vocative", "ओकारः सम्बुद्धिनिमित्तः अस्ति वा इति परीक्ष्यते।", "Check that the o is caused by the vocative form of address.", "ഓകാരം സംബോധനരൂപം കൊണ്ടാണോ വന്നത് എന്ന് പരിശോധിക്കുക."),
        ("२. शाकल्यमतम् | Apply the stated view", "शाकल्याचार्यस्य मतेन विकल्पः स्वीक्रियते।", "The Kāśikā presents this according to Śākalya's view; the mention allows optionality.", "ശാകല്യന്റെ മതപ്രകാരം ഐച്ഛികത അംഗീകരിക്കുന്നു."),
        ("३. इत्-परत्वम् | Check following sound", "अनार्षे इतिशब्दे परतः स्थितिः अपेक्ष्यते।", "The relevant following context is non-Vedic/non-ṛṣi usage before इति.", "അനാർഷമായ ഇതി എന്നതിനു മുമ്പുള്ള സ്ഥിതി പരിശോധിക്കുക."),
        ("४. संज्ञा | Assign Pragṛhya", "एतेषु शर्तेषु सिद्धेषु सम्बुद्धिनिमित्तः ओकारः प्रगृह्यसंज्ञकः।", "When the stated conditions hold, the vocative o receives Pragṛhya-saṃjñā.", "നിബന്ധനകൾ ശരിയായാൽ സംബോധനത്തിലെ ഓകാരത്തിന് പ്രഗൃഹ്യസഞ്ജ്ഞ നൽകുക."),
        ("५. विकल्परूपाणि | Compare forms", "वायो इति, वायविति इति विकल्परूपे काशिकया दर्शिते।", "Compare वायो and वायव् as the alternatives cited by the Kāśikā.", "കാശിക പറയുന്ന വായോ, വായവ് എന്നീ ഐച്ഛികരൂപങ്ങൾ താരതമ്യം ചെയ്യുക.")
    ],
    "1.1.17": [
        ("१. अनुवृत्तिः | Carry forward conditions", "शाकल्यस्य, इतौ, अनार्षे इति पूर्वसूत्रात् अनुवर्तते।", "Carry forward Śākalya's view, the following इति context, and non-Vedic usage.", "ശാകല്യന്റെ മതം, ഇതി-സന്ദർഭം, അനാർഷപ്രയോഗം എന്നീ മുൻനിബന്ധനകൾ തുടരുന്നു."),
        ("२. पदनिर्णयः | Identify उञ्", "उञ् इति निपातः परीक्ष्यते।", "Identify the particle उञ्.", "ഉഞ് എന്ന നിപാതം തിരിച്ചറിയുക."),
        ("३. इतौ स्थितिः | Check context", "अनार्षे इतिशब्दे परतः उञ् अस्ति वा इति पश्येत्।", "Check that उञ् occurs before इति in the specified non-Vedic context.", "നിർദ്ദിഷ്ട അനാർഷസന്ദർഭത്തിൽ ഉഞ് ഇതിക്ക് മുമ്പാണോ എന്ന് പരിശോധിക്കുക."),
        ("४. संज्ञा | Assign designation", "शाकल्यस्य मतेन उञः प्रगृह्यसंज्ञा भवति।", "According to Śākalya, उञ् receives Pragṛhya-saṃjñā; the rule is optional in this account.", "ശാകല്യന്റെ മതപ്രകാരം ഉഞിന് പ്രഗൃഹ്യസഞ്ജ്ഞ ലഭിക്കുന്നു; ഇവിടെ അത് ഐച്ഛികമാണ്.")
    ],
    "1.1.18": [
        ("१. पूर्वप्रसङ्गः | Carry forward context", "उञः, इतौ, अनार्षे इति पूर्वसूत्रस्य प्रसङ्गः अनुवर्तते।", "Carry forward the उञ् + इति + non-Vedic context from the preceding rules.", "മുൻസൂത്രങ്ങളിലെ ഉഞ് + ഇതി + അനാർഷസന്ദർഭം തുടരുന്നു."),
        ("२. आदेशः | Apply substitution", "उञः स्थाने ऊँ इति आदेशः भवति।", "The Kāśikā describes ऊँ as the substitute for उञ् in this context.", "ഈ സന്ദർഭത്തിൽ ഉഞിന് പകരം ഊँ എന്ന ആദേശം വരുന്നു."),
        ("३. आदेशलक्षणम् | Record features", "आदेशः दीर्घः अनुनासिकश्च।", "Record the substitute's two stated features: long and nasalised.", "ആദേശത്തിന്റെ രണ്ട് സവിശേഷതകൾ രേഖപ്പെടുത്തുക: ദീർഘവും അനുനാസികവും."),
        ("४. संज्ञा तथा विकल्पः | Designation and optionality", "ऊँ-आदेशः प्रगृह्यसंज्ञकः; शाकल्यग्रहणात् विकल्पेन अन्ये रूपे अपि।", "The substitute receives Pragṛhya-saṃjñā; Śākalya's optionality means alternatives remain. The transmitted middle form is textually uncertain.", "ആദേശത്തിന് പ്രഗൃഹ്യസഞ്ജ്ഞ ലഭിക്കുന്നു; ശാകല്യന്റെ ഐച്ഛികത മൂലം മറ്റു രൂപങ്ങളും നിലനിൽക്കും. നടുവിലെ രൂപത്തിന്റെ പാഠം സംശയാസ്പദമാണ്.")
    ],
    "1.1.19": [
        ("१. पूर्वनिवृत्तिः | Drop inherited conditions", "शाकल्यस्य, इतौ, अनार्षे इति पूर्वनियमाः अत्र निवर्तन्ते।", "The Kāśikā explicitly says the conditions from the preceding rules cease here.", "മുൻസൂത്രങ്ങളിലെ ശാകല്യൻ, ഇതി, അനാർഷം എന്നീ നിബന്ധനകൾ ഇവിടെ അവസാനിക്കുന്നു."),
        ("२. अन्त्यस्वरः | Check ending", "शब्दरूपम् ईदन्तं वा ऊदन्तं वा भवेत्।", "The form must end in ī or ū.", "പദരൂപം ഈകാരാന്തമോ ഊകാരാന്തമോ ആയിരിക്കണം."),
        ("३. अर्थपरीक्षा | Check locative meaning", "रूपं सप्तम्यर्थे वर्तमानम् अस्ति वा इति परीक्ष्यते।", "Confirm that the form is used in the locative sense; surface ending alone is insufficient.", "രൂപം സപ്തമ്യർത്ഥത്തിൽ ഉപയോഗിക്കുന്നുണ്ടോ എന്ന് പരിശോധിക്കുക; അന്ത്യസ്വരം മാത്രം മതിയല്ല."),
        ("४. संज्ञा | Assign Pragṛhya", "ईदन्तत्वे/ऊदन्तत्वे तथा सप्तम्यर्थे सति प्रगृह्यसंज्ञा।", "If both the ending and locative-meaning conditions hold, assign Pragṛhya-saṃjñā.", "അന്ത്യസ്വരവും സപ്തമ്യർത്ഥവും ശരിയെങ്കിൽ പ്രഗൃഹ്യസഞ്ജ്ഞ നൽകുക."),
        ("५. काशिकाप्रदर्शितरूपाणि | Follow the cited analysis", "मामक्याम् इति प्राप्ते मामकी; तन्वाम् इति प्राप्ते तनू इति काशिका दर्शयति।", "The Kāśikā discusses the expected forms मामक्याम् and तन्वाम् and the cited forms मामकी and तनू. It separately notes the ड substitution after अग्नि.", "മാമക്യാം, തന്വാം എന്നീ പ്രതീക്ഷിതരൂപങ്ങളും മാമകീ, തനൂ എന്നീ ഉദ്ധരിച്ച രൂപങ്ങളും കാശിക ചർച്ച ചെയ്യുന്നു. അഗ്നിക്ക് ശേഷമുള്ള ഡ്-ആദേശം വേറെയും പറയുന്നു.")
    ]
}

st.markdown(f"""
<div class="hero">
<h1>प्रगृह्यविश्लेषकः</h1>
<h3>PRAGṚHYA VIŚLEṢAKAḤ</h3>
<p>काशिकाधारितः त्रिभाषिकः अध्ययन-सहायकः · A trilingual Kāśikā-based learning and analysis tool</p>
</div>
""", unsafe_allow_html=True)

st.info("पाठाधारः: उपयोगकर्त्रा प्रदत्तः काशिकावृत्तिपाठः। व्याख्याः अध्ययनसहायकाः; मूलपाठस्य विकल्पाः न।")

tabs = st.tabs(["सूत्रान्वेषणम् | Sūtra Explorer", "प्रक्रियाविश्लेषणम् | Prakriyā", "अभ्यासः | Quiz", "परियोजना | About"])

with tabs[0]:
    st.subheader("नव प्रगृह्यसूत्राणि | The nine Pragṛhya Sūtras")
    query = st.text_input("Search / अन्वेषणम् / തിരയുക", placeholder="1.1.11, द्विवचनम्, निपातः, सप्तमी ...").strip().lower()
    filtered = [x for x in SUTRAS if not query or query in " ".join([x["number"],x["sutra"],x["topic"],x["kashika"],x["examples"]]).lower()]
    left, right = st.columns([0.85, 1.65], gap="large")
    with left:
        labels = [f'{x["number"]}  |  {x["sutra"]}' for x in filtered]
        if labels:
            selected = st.radio("Select a sūtra", labels, label_visibility="collapsed")
            item = filtered[labels.index(selected)]
        else:
            item = None
            st.warning("No matching sūtra.")
    with right:
        if item:
            st.markdown(f'<div class="panel"><div class="small">AṢṬĀDHYĀYĪ {item["number"]}</div><div class="sutra">{item["sutra"]}</div><b>{item["topic"]}</b></div>', unsafe_allow_html=True)
            st.markdown("### काशिकावृत्तिः | Original Kāśikā passage")
            with st.expander("Show complete source passage", expanded=True):
                st.text(item["kashika"])
            st.markdown("### व्याख्या | Explanation")
            c1,c2,c3 = st.tabs(["संस्कृतम्","English","മലയാളം"])
            with c1: st.write(item["sa"])
            with c2: st.write(item["en"])
            with c3: st.write(item["ml"])
            st.markdown("### उदाहरणानि | Examples")
            st.write(item["examples"])
            st.markdown("### शर्ताः, निषेधाः, टिप्पणी | Conditions and cautions")
            st.write(item["cautions"])
            st.markdown("### आधुनिकभाषावैज्ञानिकसम्बन्धः | Computational linguistics")
            st.write(item["modern"])

with tabs[1]:
    st.subheader("प्रक्रियाविश्लेषणम् | Step-by-step grammatical analysis")
    nums = [x["number"] for x in SUTRAS]
    num = st.selectbox("Choose a sūtra", nums, key="prakriya_select")
    item = next(x for x in SUTRAS if x["number"] == num)
    st.markdown(f'<div class="panel"><div class="sutra">{item["sutra"]}</div><b>{item["number"]}</b></div>', unsafe_allow_html=True)
    st.markdown("### क्रमिकप्रक्रिया | Step-by-step rule application")
    for idx, (heading, sa_step, en_step, ml_step) in enumerate(PRAKRIYA_STEPS[num], start=1):
        with st.container(border=True):
            st.markdown(f"**{heading}**")
            x, y, z = st.tabs(["संस्कृतम्", "English", "മലയാളം"])
            with x: st.write(sa_step)
            with y: st.write(en_step)
            with z: st.write(ml_step)
    st.markdown("### काशिकायाः विस्तृतप्रक्रियाटिप्पणी | Source-based process note")
    a,b,c = st.tabs(["संस्कृतम्","English","മലയാളം"])
    with a: st.write(item["prakriya"])
    with b: st.write(item["prakriya_en"])
    with c: st.write(item["prakriya_ml"])
    st.info("महत्त्वपूर्णम्: अत्र क्रमिकाः चरणाः सूत्रस्य शर्तानां परीक्षणं तथा संज्ञा/आदेशप्रयोगं दर्शयन्ति। काशिकया न दत्ताः पूर्णाः धातु-प्रत्यय-व्युत्पत्तयः कल्पिताः न सन्ति।")
    st.warning("सीमा: एषा नियमाधारित-अध्ययनप्रक्रिया अस्ति, पूर्णा धातुपाठ-प्रत्यय-आधारित-स्वचालित-प्रक्रिया न।")

with tabs[2]:
    st.subheader("लघ्वभ्यासः | Quick knowledge check")
    questions = [
        {"q":"1.1.11 मध्ये द्वौ मुख्यौ शर्तौ कौ?", "opts":["द्विवचनत्वम् तथा ई/ऊ/ए-अन्तत्वम्","केवलम् ईकारान्तत्वम्","केवलं निपातत्वम्"],"ans":"द्विवचनत्वम् तथा ई/ऊ/ए-अन्तत्वम्","why":"The Kāśikā requires both dual number and the specified final vowel."},
        {"q":"1.1.14 मध्ये कः निपातः वर्जितः?", "opts":["आङ्","उ","इ"],"ans":"आङ्","why":"The rule excludes आङ्."},
        {"q":"1.1.15 मध्ये किम् अनुवर्तते?", "opts":["निपातः","सप्तमी","द्विवचनम्"],"ans":"निपातः","why":"The Kāśikā explicitly says निपात इति वर्तते."},
        {"q":"1.1.19 मध्ये मुख्यः अर्थसम्बन्धः कः?", "opts":["सप्तम्यर्थः","सम्बुद्धिः","द्विवचनम्"],"ans":"सप्तम्यर्थः","why":"The rule concerns forms used in the locative sense."}
    ]
    for i,q in enumerate(questions):
        st.markdown(f"**{i+1}. {q['q']}**")
        ans = st.radio("Choose one", q["opts"], key=f"quiz_{i}", label_visibility="collapsed")
        if st.button("Check answer", key=f"check_{i}"):
            if ans == q["ans"]: st.success("Correct. " + q["why"])
            else: st.error("Not quite. " + q["why"])

with tabs[3]:
    st.subheader("परियोजनायाः परिचयः | About this project")
    st.write("A focused, explainable learning tool for Aṣṭādhyāyī 1.1.11–1.1.19 through the Kāśikā.")
    st.markdown("### निर्मात्री | About the creator")
    creator_col, bio_col = st.columns([1, 2], gap="large")
    with creator_col:
        if os.path.exists("creator.jpg"):
            st.image("creator.jpg", caption="Bhadra Thanwangi Varma", use_container_width=True)
        elif os.path.exists("creator.png"):
            st.image("creator.png", caption="Bhadra Thanwangi Varma", use_container_width=True)
        else:
            st.info("Creator portrait will appear here once creator.jpg or creator.png is added to the GitHub repository.")
    with bio_col:
        st.markdown("**Bhadra Thanwangi Varma**")
        st.write("A Sanskrit grammar student with an academic interest in Pāṇinian Vyākaraṇa, traditional Sanskrit śāstra and computational linguistics. This project was developed to explore how traditional grammatical analysis can be presented through a clear, accessible, trilingual digital learning tool.")
        st.write("The project brings together the Kāśikā's explanations of the Pragṛhya rules with structured learning notes in Sanskrit, English and Malayalam.")
    st.markdown("""
**मुख्यविशेषताः | Main features**
- मूलकाशिकापाठः — original source passage
- संस्कृत, English, മലയാളം व्याख्याः — trilingual explanations
- प्रक्रियाविश्लेषणम् — cautious, source-grounded derivational discussion
- उदाहरणानि, निषेधाः, शर्ताः — examples, exclusions and conditions
- लघ्वभ्यासः — interactive quiz

**सीमाः | Limitations**

This is not a complete Sanskrit parser or a complete implementation of the Aṣṭādhyāyī. The rule explanations are learning aids. Full derivations, disputed readings, Vedic accents and textual variants require checking against the prescribed edition and relevant grammatical sources.
""")
    st.caption("Version 3.0 · Python + Streamlit · Sanskrit / English / Malayalam")

st.divider()
st.caption("प्रगृह्यविश्लेषकः · Source text supplied for this project; explanations should be checked against the prescribed edition.")
