# -*- coding: utf-8 -*-
"""
Built-in Canara Bank Fixed Point BC Error Knowledge Base.
Source: CNB USER MANUAL NEW ONE / Common Errors codes.pdf
(Document heading: "As on 07.01.2025", 36 entries across 3 sections.)
"""

from __future__ import annotations

CATEGORIES = {
    "application": {
        "en": "Application Related Errors",
        "ta": "ஆப் சம்பந்தப்பட்ட பிழைகள்",
        "te": "యాప్ సంబంధిత లోపాలు",
        "hi": "ऐप से जुड़ी त्रुटियाँ",
    },
    "transaction": {
        "en": "Transaction Related Errors",
        "ta": "பரிவர்த்தனை பிழைகள்",
        "te": "లావాదేవీ లోపాలు",
        "hi": "लेनदेन से जुड़ी त्रुटियाँ",
    },
    "rd_service": {
        "en": "RD Service Related Errors",
        "ta": "RD சேவை பிழைகள்",
        "te": "RD సేవ లోపాలు",
        "hi": "RD सर्विस से जुड़ी त्रुटियाँ",
    },
}

VERIFY_MESSAGES = {
    "en": (
        "I could not identify this error. Please verify your error code or message and try once again."
    ),
    "ta": (
        "இந்தப் பிழையை என்னால் கண்டறிய முடியவில்லை. உங்கள் பிழைக் குறியீடு அல்லது செய்தியை மீண்டும் சரிபார்த்து, இன்னொரு முறை முயற்சிக்கவும்."
    ),
    "te": (
        "ఈ లోపాన్ని నేను గుర్తించలేకపోయాను. దయచేసి మీ ఎర్రర్ కోడ్ లేదా మెసేజ్‌ను మళ్లీ సరిచూసి, మరోసారి ప్రయత్నించండి."
    ),
    "hi": (
        "मैं इस त्रुटि की पहचान नहीं कर सका। कृपया अपना एरर कोड या मैसेज दोबारा जाँचें और एक बार फिर से प्रयास करें।"
    ),
}

ESCALATION_MESSAGES = {
    "en": (
        "As of now, I don't have the solution for this error. "
        "I will escalate this error to our team, and they will contact you shortly."
    ),
    "ta": (
        "தற்போது இந்தப் பிழைக்கான தீர்வு என்னிடம் இல்லை. "
        "இந்தப் பிழையை எங்கள் குழுவிற்கு (team) அனுப்புகிறேன், அவர்கள் விரைவில் உங்களைத் தொடர்பு கொள்வார்கள்."
    ),
    "te": (
        "ప్రస్తుతానికి ఈ లోపానికి నా వద్ద పరిష్కారం లేదు. "
        "ఈ లోపాన్ని మా బృందానికి (team) పంపిస్తున్నాను, వారు త్వరలోనే మిమ్మల్ని సంప్రదిస్తారు."
    ),
    "hi": (
        "फ़िलहाल इस त्रुटि का समाधान मेरे पास उपलब्ध नहीं है। "
        "मैं इस त्रुटि को हमारी टीम को भेज रहा हूँ, वे शीघ्र ही आपसे संपर्क करेंगे।"
    ),
}

ERRORS = [
    # ------------------------------------------------------------------
    # (A) Application related errors (Sl No 1–16)
    # ------------------------------------------------------------------
    {
        "id": 1,
        "category": "application",
        "codes": ["connection", "server", "timeout", "timed out"],
        "display_code": "CONN / TIMEOUT",
        "title": "Connection / Server Timeout",
        "error_en": (
            "i. Connection could not be established\n"
            "ii. No response from Server\n"
            "iii. Server Connection Timed out"
        ),
        "keywords": [
            "connection could not be established", "no response from server",
            "server connection timed out", "timed out", "server timeout",
            "network", "wifi", "mobile data", "no response", "server down",
            "to wing", "technical group",
            # Multilingual voice hints
            "நெட்வொர்க்", "சர்வர்", "இணையம்", "வைபை",
            "నెట్‌వర్క్", "సర్వర్", "ఇంటర్నెట్", "వైఫై",
            "नेटवर्क", "सर्वर", "इंटरनेट", "वाईफाई", "कनेक्शन",
        ],
        "solution": {
            "en": (
                "1. Check the mobile network or Wi-Fi connectivity and try again.\n"
                "2. Make sure the BC Agent is using the latest version of the BC Application.\n"
                "3. If this issue continues across all terminals, contact the Technical group TO Wing."
            ),
            "ta": (
                "1. மொபைல் நெட்வொர்க் அல்லது Wi-Fi இணைப்பைச் சரிபார்த்து மீண்டும் முயற்சிக்கவும்.\n"
                "2. BC ஏஜென்ட், BC ஆப்பின் புதிய பதிப்பை (latest version) பயன்படுத்துகிறாரா என்று உறுதிப்படுத்தவும்.\n"
                "3. இந்தப் பிரச்சனை அனைத்து டெர்மினல்களிலும் தொடர்ந்து ஏற்பட்டால், Technical group TO Wing-ஐ தொடர்பு கொள்ளவும்."
            ),
            "te": (
                "1. మొబైల్ నెట్‌వర్క్ లేదా Wi-Fi కనెక్షన్‌ను తనిఖీ చేసి మళ్లీ ప్రయత్నించండి.\n"
                "2. BC ఏజెంట్, BC యాప్ యొక్క తాజా వెర్షన్‌ను (latest version) ఉపయోగిస్తున్నారని నిర్ధారించుకోండి.\n"
                "3. ఈ సమస్య అన్ని టెర్మినల్స్‌లో కొనసాగితే, Technical group TO Wing ను సంప్రదించండి."
            ),
            "hi": (
                "1. मोबाइल नेटवर्क या Wi-Fi कनेक्टिविटी चेक करें और दोबारा प्रयास करें।\n"
                "2. सुनिश्चित करें कि BC एजेंट, BC ऐप का लेटेस्ट वर्ज़न इस्तेमाल कर रहे हैं।\n"
                "3. अगर यह समस्या सभी टर्मिनल पर लगातार आ रही है, तो Technical group TO Wing से संपर्क करें।"
            ),
        },
    },
    {
        "id": 2,
        "category": "application",
        "codes": ["DB123"],
        "display_code": "DB123",
        "title": "Username not present in Database",
        "error_en": "DB123: Username not present in Database",
        "keywords": [
            "db123", "db 123", "username not present", "not present in database",
            "invalid agent code", "agent code", "8 digit", "1xxxxxxx", "login",
            "யூசர்நேம்", "ஏஜென்ட் கோட்", "డేటాబేస్", "ఏజెంట్ కోడ్", "यूज़रनेम", "एजेंट कोड",
        ],
        "solution": {
            "en": (
                "This error happens when an invalid Agent Code is entered in the BC Application.\n"
                "Enter the correct 8-digit Agent Code while logging in. The Agent Code starts with 1 (format: 1XXXXXXX)."
            ),
            "ta": (
                "BC ஆப்பில் தவறான ஏஜென்ட் கோடை உள்ளிடும்போது இந்தப் பிழை வரும்.\n"
                "லாகின் செய்யும்போது சரியான 8 இலக்க ஏஜென்ட் கோடை உள்ளிடவும். ஏஜென்ட் கோட் 1 என்ற எண்ணில் தொடங்கும் (1XXXXXXX)."
            ),
            "te": (
                "BC యాప్‌లో తప్పు ఏజెంట్ కోడ్ ఎంటర్ చేసినప్పుడు ఈ లోపం వస్తుంది.\n"
                "లాగిన్ చేసేటప్పుడు సరైన 8 అంకెల ఏజెంట్ కోడ్ ఎంటర్ చేయండి. ఏజెంట్ కోడ్ 1 తో మొదలవుతుంది (1XXXXXXX)."
            ),
            "hi": (
                "यह त्रुटि तब आती है जब BC ऐप में गलत एजेंट कोड डाला जाता है।\n"
                "लॉगिन करते समय सही 8 अंकों का एजेंट कोड दर्ज करें। एजेंट कोड 1 से शुरू होता है (1XXXXXXX)।"
            ),
        },
    },
    {
        "id": 3,
        "category": "application",
        "codes": ["DB126"],
        "display_code": "DB126",
        "title": "Already Device is assigned in given platform",
        "error_en": "DB126: Already Device is assigned in given platform",
        "keywords": [
            "db126", "db 126", "already device is assigned", "device assigned",
            "given platform", "tab serial", "mapped for a different agent",
            "multiple agent id", "same tab",
            "டிவைஸ் அசைன்", "டேப்", "డివైస్ అసైన్", "టాబ్", "डिवाइस असाइन", "टैब",
        ],
        "solution": {
            "en": (
                "When a BC Agent logs in for the first time, the Agent Code and TAB serial number are automatically mapped together.\n"
                "DB126 appears when a new agent tries to log in on a TAB already mapped to another Agent Code.\n"
                "BC Agents must use only the TAB and Agent ID assigned to them. Multiple Agent ID logins on the same TAB are not permitted."
            ),
            "ta": (
                "ஒரு BC ஏஜென்ட் முதன்முறை லாகின் செய்யும்போது, ஏஜென்ட் கோடும் TAB சீரியல் எண்ணும் தானாகவே இணைக்கப்படும்.\n"
                "வேறொரு ஏஜென்ட் கோடுடன் இணைக்கப்பட்ட TAB-ல் புதிய ஏஜென்ட் லாகின் செய்ய முயன்றால் DB126 பிழை வரும்.\n"
                "ஒவ்வொரு ஏஜென்ட்டும் தனக்கு வழங்கப்பட்ட TAB மற்றும் ஏஜென்ட் ID-ஐ மட்டுமே பயன்படுத்த வேண்டும். ஒரே TAB-ல் பல ஏஜென்ட் ID லாகின் செய்ய அனுமதி இல்லை."
            ),
            "te": (
                "ఒక BC ఏజెంట్ మొదటిసారి లాగిన్ అయినప్పుడు, ఏజెంట్ కోడ్ మరియు TAB సీరియల్ నంబర్ ఆటోమేటిక్‌గా మ్యాప్ అవుతాయి.\n"
                "ఇప్పటికే వేరే ఏజెంట్ కోడ్‌కు మ్యాప్ అయిన TAB లో కొత్త ఏజెంట్ లాగిన్ అవ్వడానికి ప్రయత్నిస్తే DB126 వస్తుంది.\n"
                "BC ఏజెంట్లు తమకు కేటాయించిన TAB మరియు ఏజెంట్ ID మాత్రమే వాడాలి. ఒకే TAB లో పలువురు ఏజెంట్ల లాగిన్ అనుమతించబడదు."
            ),
            "hi": (
                "जब कोई BC एजेंट पहली बार लॉगिन करता है, तो एजेंट कोड और TAB का सीरियल नंबर अपने आप मैप हो जाते हैं।\n"
                "DB126 तब आता है जब कोई नया एजेंट ऐसे TAB पर लॉगिन करने की कोशिश करे जो पहले से दूसरे एजेंट कोड से मैप है।\n"
                "BC एजेंट को केवल अपना assigned TAB और एजेंट ID ही इस्तेमाल करना है। एक ही TAB पर कई एजेंट ID से लॉगिन की अनुमति नहीं है।"
            ),
        },
    },
    {
        "id": 4,
        "category": "application",
        "codes": ["EJLog", "EJlog"],
        "display_code": "EJLOG",
        "title": "Previous transaction EJLog posting failed",
        "error_en": "EJLog posting- Previous transaction EJlog posting failed",
        "keywords": [
            "ejlog", "ej log", "ejlog posting", "previous transaction ejlog",
            "posting failed", "clear data", "cache", "permissions",
            "கேஷ்", "கிளியர் டேட்டா", "క్యాచ్", "క్లియర్ డేటా", "कैश", "क्लियर डेटा",
        ],
        "solution": {
            "en": (
                "Clear the data storage and cache memory of the Canara Bank BC Application.\n"
                "Then log in again, allow all requested permissions, and retry the transaction."
            ),
            "ta": (
                "Canara Bank BC ஆப்பின் data storage மற்றும் cache memory-ஐ clear செய்யவும்.\n"
                "பிறகு மீண்டும் லாகின் செய்து, கேட்கும் அனைத்து permissions-ஐயும் வழங்கி, பரிவர்த்தனையை மீண்டும் செய்யவும்."
            ),
            "te": (
                "Canara Bank BC యాప్ యొక్క data storage మరియు cache memory ని క్లియర్ చేయండి.\n"
                "తరువాత మళ్లీ లాగిన్ చేసి, అన్ని permissions ఇచ్చి లావాదేవీని తిరిగి చేయండి."
            ),
            "hi": (
                "Canara Bank BC ऐप का data storage और cache memory क्लियर करें।\n"
                "फिर दोबारा लॉगिन करें, सभी माँगी गई permissions allow करें और लेनदेन फिर से करें।"
            ),
        },
    },
    {
        "id": 5,
        "category": "application",
        "codes": ["FETCH_BC"],
        "display_code": "FETCH BC",
        "title": "Device is not mapped for this BC",
        "error_en": "Fetch BC Details Failed\nDevice is not mapped for this BC. Do you want to map your device?",
        "keywords": [
            "fetch bc details failed", "fetch bc", "device is not mapped",
            "do you want to map your device", "map your device", "click yes", "pop-up",
            "மேப்", "మ్యాప్", "मैप",
        ],
        "solution": {
            "en": "Click YES on the pop-up message shown on the screen and continue.",
            "ta": "திரையில் தோன்றும் pop-up செய்தியில் YES என்பதை கிளிக் செய்து தொடரவும்.",
            "te": "స్క్రీన్‌పై కనిపించే pop-up మెసేజ్‌లో YES క్లిక్ చేసి కొనసాగండి.",
            "hi": "स्क्रीन पर दिख रहे pop-up मैसेज में YES पर क्लिक करें और आगे बढ़ें।",
        },
    },
    {
        "id": 6,
        "category": "application",
        "codes": ["521"],
        "display_code": "521",
        "title": "Operating beyond set boundary (20 km)",
        "error_en": "521: Operating beyond set boundary. Kindly operate within set boundary",
        "keywords": [
            "521", "operating beyond set boundary", "beyond set boundary",
            "set boundary", "20 km", "20km", "geo boundary", "base location",
            "radius", "cbc", "bc section", "ho",
            "20 கிலோமீட்டர்", "எல்லை", "20 కిలోమీటర్లు", "బౌండరీ", "20 किलोमीटर", "बाउंड्री", "लोकेशन",
        ],
        "solution": {
            "en": (
                "As per regulatory rules, a BC Agent can log in and perform transactions only within a 20 km radius of the base location.\n"
                "Resolution: Perform transactions within the 20 km radius. If you are already inside 20 km and still see this error, the CBC must send a request with proper justification to update the agent's base location to BC Section, HO."
            ),
            "ta": (
                "விதிமுறைகளின்படி, BC ஏஜென்ட் தனது base location-லிருந்து 20 கிலோமீட்டர் சுற்றளவில் மட்டுமே லாகின் மற்றும் பரிவர்த்தனை செய்ய முடியும்.\n"
                "தீர்வு: 20 கிலோமீட்டர் சுற்றளவுக்குள் இருந்து பரிவர்த்தனை செய்யவும். ஏற்கனவே 20 கிலோமீட்டருக்குள் இருந்தும் இந்தப் பிழை வந்தால், சரியான காரணத்துடன் agent base location-ஐ புதுப்பிக்க CBC மூலம் BC Section, HO-க்கு கோரிக்கை அனுப்ப வேண்டும்."
            ),
            "te": (
                "నియమాల ప్రకారం, BC ఏజెంట్ తన base location నుండి 20 కిలోమీటర్ల పరిధిలో మాత్రమే లాగిన్ చేసి లావాదేవీలు చేయగలరు.\n"
                "పరిష్కారం: 20 కిలోమీటర్ల పరిధిలోనే లావాదేవీ చేయండి. మీరు ఇప్పటికే 20 కిలోమీటర్ల లోపు ఉండి కూడా ఈ లోపం వస్తే, సరైన కారణంతో ఏజెంట్ base location అప్‌డేట్ చేయడానికి CBC ద్వారా BC Section, HO కు రిక్వెస్ట్ పంపాలి."
            ),
            "hi": (
                "नियमों के अनुसार, BC एजेंट अपनी base location से केवल 20 किलोमीटर के दायरे में ही लॉगिन और लेनदेन कर सकता है।\n"
                "समाधान: 20 किलोमीटर के अंदर रहकर लेनदेन करें। अगर आप पहले से 20 किलोमीटर के भीतर हैं और फिर भी यह त्रुटि आ रही है, तो CBC को सही कारण के साथ base location अपडेट करने के लिए BC Section, HO को अनुरोध भेजना होगा।"
            ),
        },
    },
    {
        "id": 7,
        "category": "application",
        "codes": ["BRANCH_BOUNDARY"],
        "display_code": "100m BRANCH",
        "title": "Inside the bank branch boundary (100 m)",
        "error_en": "BC Location Update\nYou are inside the bank branch boundary.",
        "keywords": [
            "bc location update", "inside the bank branch boundary",
            "bank branch boundary", "branch boundary", "100 meter", "100m",
            "100 metres", "linked branch",
            "பிராஞ்ச்", "100 மீட்டர்", "బ్రాంచ్", "100 మీటర్లు", "ब्रांच", "100 मीटर",
        ],
        "solution": {
            "en": (
                "A BC Agent cannot log in or do transactions within a 100 meter radius of the linked Branch.\n"
                "Resolution: Move at least 100 meters outside the branch boundary and retry. If you are already outside 100 meters and still get this error, the CBC must request an update to the agent's base location or linked branch location with proper justification to BC Section, HO."
            ),
            "ta": (
                "இணைக்கப்பட்ட வங்கிக் கிளையிலிருந்து (linked Branch) 100 மீட்டர் சுற்றளவுக்குள் BC ஏஜென்ட் லாகின் அல்லது பரிவர்த்தனை செய்ய முடியாது.\n"
                "தீர்வு: கிளை எல்லையிலிருந்து குறைந்தது 100 மீட்டர் வெளியே சென்று முயற்சிக்கவும். ஏற்கனவே 100 மீட்டருக்கு வெளியே இருந்தும் இந்தப் பிழை வந்தால், CBC சரியான காரணத்துடன் BC Section, HO-க்கு கோரிக்கை அனுப்ப வேண்டும்."
            ),
            "te": (
                "లింక్ అయిన బ్యాంక్ బ్రాంచ్ నుండి 100 మీటర్ల పరిధిలో BC ఏజెంట్ లాగిన్ లేదా లావాదేవీలు చేయలేరు.\n"
                "పరిష్కారం: బ్రాంచ్ బౌండరీకి కనీసం 100 మీటర్ల బయటకు వెళ్లి ప్రయత్నించండి. ఇప్పటికే 100 మీటర్ల బయట ఉండి కూడా ఈ లోపం వస్తే, CBC సరైన కారణంతో BC Section, HO కు అప్‌డేట్ రిక్వెస్ట్ పంపాలి."
            ),
            "hi": (
                "लिंक की गई बैंक ब्रांच के 100 मीटर दायरे के अंदर BC एजेंट लॉगिन या लेनदेन नहीं कर सकता।\n"
                "समाधान: ब्रांच बाउंड्री से कम से कम 100 मीटर बाहर जाकर प्रयास करें। अगर आप पहले से 100 मीटर से बाहर हैं और फिर भी यह त्रुटि आ रही है, तो CBC को सही कारण के साथ BC Section, HO को लोकेशन अपडेट का अनुरोध भेजना होगा।"
            ),
        },
    },
    {
        "id": 8,
        "category": "application",
        "codes": ["521"],
        "display_code": "521 GEO",
        "title": "Missing geo coordinates in request",
        "error_en": "521: Missing geo coordinates in request",
        "keywords": [
            "missing geo coordinates", "geo coordinates", "521 missing",
            "coordinates in request", "missing geo",
            "ஜியோ", "జియో", "जियो कोऑर्डिनेट्स",
        ],
        "solution": {
            "en": (
                "The CBC must send a request to update the agent's Base Location with proper justification to BC Section, HO."
            ),
            "ta": (
                "சரியான காரணத்துடன் (justification) ஏஜென்ட்டின் Base Location-ஐ புதுப்பிக்க, CBC மூலம் BC Section, HO-க்கு கோரிக்கை அனுப்ப வேண்டும்."
            ),
            "te": (
                "సరైన కారణంతో (justification) ఏజెంట్ Base Location ను అప్‌డేట్ చేయడానికి CBC ద్వారా BC Section, HO కు రిక్వెస్ట్ పంపాలి."
            ),
            "hi": (
                "एजेंट की Base Location अपडेट करने के लिए CBC को सही कारण (justification) के साथ BC Section, HO को अनुरोध भेजना होगा।"
            ),
        },
    },
    {
        "id": 9,
        "category": "application",
        "codes": ["360"],
        "display_code": "360",
        "title": "PAN consent not given by agent",
        "error_en": "360: Consent is not given by agent for the use of PAN number",
        "keywords": [
            "360", "consent is not given", "pan number", "pan consent",
            "consent", "use of pan", "re-login",
            "பான்", "పాన్", "पैन", "कंसेंट",
        ],
        "solution": {
            "en": (
                "As per regulatory requirements, a BC Agent must provide consent for PAN number usage in the BC Application.\n"
                "Resolution: Log out and log in again. During re-login, accept and provide consent for PAN number usage."
            ),
            "ta": (
                "விதிமுறைகளின்படி, BC ஆப்பில் PAN எண் பயன்பாட்டிற்கு ஏஜென்ட் கண்டிப்பாக ஒப்புதல் (consent) வழங்க வேண்டும்.\n"
                "தீர்வு: லாக் அவுட் செய்து மீண்டும் லாகின் செய்யவும். மறுபடி லாகின் செய்யும்போது PAN எண்ணிற்கான ஒப்புதலை வழங்கவும்."
            ),
            "te": (
                "నియమాల ప్రకారం, BC యాప్‌లో PAN నంబర్ వినియోగానికి ఏజెంట్ తప్పనిసరిగా అంగీకారం (consent) ఇవ్వాలి.\n"
                "పరిష్కారం: లాగ్ అవుట్ చేసి మళ్లీ లాగిన్ చేయండి. తిరిగి లాగిన్ అయ్యేటప్పుడు PAN నంబర్ కన్సెంట్ ఇవ్వండి."
            ),
            "hi": (
                "नियमों के अनुसार, BC ऐप में PAN नंबर के उपयोग के लिए एजेंट को सहमति (consent) देना अनिवार्य है।\n"
                "समाधान: लॉग आउट करके दोबारा लॉगिन करें। री-लॉगिन के दौरान PAN नंबर के लिए अपनी सहमति दें।"
            ),
        },
    },
    {
        "id": 10,
        "category": "application",
        "codes": ["999:248", "248"],
        "display_code": "999:248",
        "title": "Biometric Bluetooth connection failed",
        "error_en": "Biometric 999:248 Bluetooth connection failed",
        "keywords": [
            "999:248", "999 248", "248", "bluetooth connection failed",
            "biometric bluetooth", "pair bluetooth", "fingerprint scanner bluetooth",
            "ப்ளூடூத்", "బ్లూటూత్", "ब्लूटूथ",
        ],
        "solution": {
            "en": (
                "Properly pair the TAB with the Bluetooth fingerprint scanner.\n"
                "If the issue is still not resolved, restart both devices and try pairing again."
            ),
            "ta": (
                "Bluetooth பிங்கர்பிரிண்ட் ஸ்கேனரை TAB உடன் சரியாக pair செய்யவும்.\n"
                "பிரச்சனை தீரவில்லை என்றால், இரு சாதனங்களையும் restart செய்து மீண்டும் pair செய்யவும்."
            ),
            "te": (
                "బ్లూటూత్ ఫింగర్‌ప్రింట్ స్కానర్‌ను TAB తో సరిగ్గా pair చేయండి.\n"
                "సమస్య పరిష్కారం కాకపోతే, రెండు డివైస్‌లను రీస్టార్ట్ చేసి మళ్లీ pair చేయండి."
            ),
            "hi": (
                "ब्लूटूथ फिंगरप्रिंट स्कैनर को TAB के साथ ठीक से pair करें।\n"
                "अगर समस्या हल नहीं होती है, तो दोनों डिवाइस को रीस्टार्ट करें और फिर से pair करें।"
            ),
        },
    },
    {
        "id": 11,
        "category": "application",
        "codes": ["APP_VERSION"],
        "display_code": "UPDATE APP",
        "title": "Application version mismatch",
        "error_en": "Application version mismatch. Please update the application.",
        "keywords": [
            "application version mismatch", "version mismatch",
            "please update the application", "update app", "latest version",
            "அப்டேட்", "வெர்ஷன்", "అప్‌డేట్", "వెర్షన్", "अपडेट", "वर्ज़न",
        ],
        "solution": {
            "en": "Update the Canara Bank BC Application to the latest version.",
            "ta": "Canara Bank BC ஆப்பை புதிய பதிப்பிற்கு (latest version) அப்டேட் செய்யவும்.",
            "te": "Canara Bank BC యాప్‌ను తాజా వెర్షన్‌కు (latest version) అప్‌డేట్ చేయండి.",
            "hi": "Canara Bank BC ऐप को लेटेस्ट वर्ज़न पर अपडेट करें।",
        },
    },
    {
        "id": 12,
        "category": "application",
        "codes": ["LOCATION_FETCH"],
        "display_code": "GPS / LOC",
        "title": "Location fetch failed",
        "error_en": "Location fetch failed!",
        "keywords": [
            "location fetch failed", "location failed", "gps failed",
            "enable location", "location service", "cannot fetch location",
            "லொகேஷன்", "జిపిఎస్", "లొకేషన్", "जीपीएस", "लोकेशन फेल",
        ],
        "solution": {
            "en": (
                "1. Make sure Location Service (GPS) is turned ON in the TAB.\n"
                "2. If still not resolved, clear data storage and cache memory of the Canara Bank BC Application, log in again, allow all permissions, and retry the transaction."
            ),
            "ta": (
                "1. TAB-ல் Location Service (GPS) ON செய்யப்பட்டுள்ளதா என்று உறுதிப்படுத்தவும்.\n"
                "2. அப்போதும் சரியாகவில்லை என்றால், Canara Bank BC ஆப்பின் data storage மற்றும் cache memory-ஐ clear செய்து, மீண்டும் லாகின் செய்து, அனைத்து permissions-ஐயும் வழங்கவும்."
            ),
            "te": (
                "1. TAB లో Location Service (GPS) ON లో ఉందని నిర్ధారించుకోండి.\n"
                "2. అయినా పరిష్కారం కాకపోతే, Canara Bank BC యాప్ యొక్క data storage మరియు cache memory క్లియర్ చేసి, మళ్లీ లాగిన్ అయ్యి అన్ని permissions ఇవ్వండి."
            ),
            "hi": (
                "1. सुनिश्चित करें कि TAB में Location Service (GPS) चालू (ON) है।\n"
                "2. अगर फिर भी समस्या बनी रहे, तो Canara Bank BC ऐप का data storage और cache memory क्लियर करें, फिर लॉगिन करके सभी permissions allow करें।"
            ),
        },
    },
    {
        "id": 13,
        "category": "application",
        "codes": ["100", "PRINTER"],
        "display_code": "PRINT (100)",
        "title": "Print Failed — Evolute Printer unable to connect",
        "error_en": "Print Failed\nEvolute Printer: (100)Unable to connect",
        "keywords": [
            "print failed", "evolute printer", "100 unable to connect",
            "unable to connect", "thermal printer", "printer not connected",
            "printer", "bluetooth printer", "(100)",
            "பிரிண்டர்", "பிரிண்ட்", "ప్రింటర్", "ప్రింట్", "प्रिंटर", "प्रिंट",
        ],
        "solution": {
            "en": "Properly pair the TAB with the Bluetooth thermal printer (Evolute Printer) and retry printing.",
            "ta": "TAB-ஐ Bluetooth thermal printer (Evolute Printer) உடன் சரியாக pair செய்து மீண்டும் பிரிண்ட் செய்யவும்.",
            "te": "TAB ను Bluetooth thermal printer (Evolute Printer) తో సరిగ్గా pair చేసి మళ్లీ ప్రింట్ చేయండి.",
            "hi": "TAB को Bluetooth thermal printer (Evolute Printer) के साथ ठीक से pair करें और दोबारा प्रिंट करें।",
        },
    },
    {
        "id": 14,
        "category": "application",
        "codes": ["illegalStateException"],
        "display_code": "JAVA ERROR",
        "title": "Exception: java.lang.illegalStateException",
        "error_en": "Exception : java.lang.illegalStateException",
        "keywords": [
            "illegalstateexception", "java.lang.illegalstateexception",
            "java exception", "illegal state",
        ],
        "solution": {
            "en": "Update the Canara Bank BC Application to the latest version.",
            "ta": "Canara Bank BC ஆப்பை புதிய பதிப்பிற்கு (latest version) அப்டேட் செய்யவும்.",
            "te": "Canara Bank BC యాప్‌ను తాజా వెర్షన్‌కు (latest version) అప్‌డేట్ చేయండి.",
            "hi": "Canara Bank BC ऐप को लेटेस्ट वर्ज़न पर अपडेट करें।",
        },
    },
    {
        "id": 15,
        "category": "application",
        "codes": ["PE100"],
        "display_code": "PE100",
        "title": "Pax Device Not Paired / Not Available",
        "error_en": "PE100: Pax Device Not Paired / Not Available",
        "keywords": [
            "pe100", "pe 100", "pax device not paired", "pax not available",
            "pin pad", "pinpad", "mpos pax", "pax device",
            "பின்பேட்", "పిన్‌ప్యాడ్", "पिनपैड",
        ],
        "solution": {
            "en": (
                "Properly pair the TAB with the PIN PAD (PAX) device through Bluetooth.\n"
                "If the issue is still not resolved, restart both devices and try again."
            ),
            "ta": (
                "PIN PAD (PAX) சாதனத்தை Bluetooth வழியாக TAB உடன் சரியாக pair செய்யவும்.\n"
                "பிரச்சனை தீரவில்லை என்றால், இரு சாதனங்களையும் restart செய்து மீண்டும் முயற்சிக்கவும்."
            ),
            "te": (
                "PIN PAD (PAX) డివైస్‌ను Bluetooth ద్వారా TAB తో సరిగ్గా pair చేయండి.\n"
                "సమస్య పరిష్కారం కాకపోతే, రెండు డివైస్‌లను రీస్టార్ట్ చేసి మళ్లీ ప్రయత్నించండి."
            ),
            "hi": (
                "PIN PAD (PAX) डिवाइस को Bluetooth के माध्यम से TAB के साथ ठीक से pair करें।\n"
                "अगर समस्या हल नहीं होती है, तो दोनों डिवाइस को रीस्टार्ट करें और फिर प्रयास करें।"
            ),
        },
    },
    {
        "id": 16,
        "category": "application",
        "codes": ["PE106", "107", "PED"],
        "display_code": "PE106 / PED",
        "title": "MPOS PAX Pin Block / Key Injection Error",
        "error_en": (
            "MPOS PAX Status\n"
            "i. PE106 : Error in getting Pin Block 107\n"
            "ii. Exception in getting Pin Block\n"
            "iii. PED Exception Key does not exist"
        ),
        "keywords": [
            "pe106", "pe 106", "pin block", "107", "ped exception",
            "key does not exist", "mpos pax status", "key injection", "re-initialize",
            "பின் பிளாக்", "పిన్ బ్లాక్", "पिन ब्लॉक",
        ],
        "solution": {
            "en": "This may be caused by a key injection issue. Click Re-initialize on the PINPAD device.",
            "ta": "இது key injection பிரச்சனையால் ஏற்படலாம். PINPAD சாதனத்தில் Re-initialize என்பதை கிளிக் செய்யவும்.",
            "te": "ఇది key injection సమస్య వల్ల కావచ్చు. PINPAD డివైస్‌లో Re-initialize పై క్లిక్ చేయండి.",
            "hi": "यह key injection की समस्या के कारण हो सकता है। PINPAD डिवाइस में Re-initialize पर क्लिक करें।",
        },
    },

    # ------------------------------------------------------------------
    # (B) Transaction related errors (Sl No 17–26)
    # ------------------------------------------------------------------
    {
        "id": 17,
        "category": "transaction",
        "codes": ["57"],
        "display_code": "57",
        "title": "Transaction not permitted to cardholder (57)",
        "error_en": "Transaction not permitted to cardholder(57)",
        "keywords": [
            "57", "not permitted to cardholder", "transaction not permitted",
            "blocked", "dormant", "cardholder",
            "பிளாக்", "டார்மெண்ட்", "బ్లాక్", "డార్మెంట్", "ब्लॉक", "डॉर्मेंट",
        ],
        "solution": {
            "en": "The customer's or the BC Agent's account is in a Blocked or Dormant state. Please contact the Branch.",
            "ta": "வாடிக்கையாளர் அல்லது BC ஏஜென்ட்டின் கணக்கு Blocked அல்லது Dormant நிலையில் உள்ளது. தயவுசெய்து கிளையை (Branch) தொடர்பு கொள்ளவும்.",
            "te": "కస్టమర్ లేదా BC ఏజెంట్ ఖాతా Blocked లేదా Dormant స్థితిలో ఉంది. దయచేసి బ్రాంచ్‌ను సంప్రదించండి.",
            "hi": "ग्राहक या BC एजेंट का खाता Blocked या Dormant स्थिति में है। कृपया ब्रांच से संपर्क करें।",
        },
    },
    {
        "id": 18,
        "category": "transaction",
        "codes": ["52"],
        "display_code": "52",
        "title": "No checking account",
        "error_en": "52: No checking account",
        "keywords": [
            "52", "no checking account", "checking account",
            "invalid account", "aadhaar not mapped", "ekyc pending",
            "செக்கிங் அக்கவுண்ட்", "ஆதார் மேப்", "ఆధార్ మ్యాప్", "आधार मैप", "ईकेवाईसी",
        ],
        "solution": {
            "en": (
                "Possible reasons:\n"
                "1. The entered customer account number is invalid.\n"
                "2. Aadhaar number is not mapped to the customer's bank account.\n"
                "3. Aadhaar is mapped, but eKYC authentication is pending at the Branch.\n"
                "Resolution: The customer must visit the Branch to update Aadhaar in the account and complete Aadhaar eKYC authentication."
            ),
            "ta": (
                "சாத்தியமான காரணங்கள்:\n"
                "1. உள்ளிடப்பட்ட வாடிக்கையாளர் கணக்கு எண் தவறானது.\n"
                "2. ஆதார் எண் வங்கிக் கணக்குடன் இணைக்கப்படவில்லை.\n"
                "3. ஆதார் இணைக்கப்பட்டிருந்தாலும், கிளையில் eKYC சரிபார்ப்பு நிலுவையில் உள்ளது.\n"
                "தீர்வு: வாடிக்கையாளர் கிளைக்குச் சென்று ஆதார் எண்ணை புதுப்பித்து, Aadhaar eKYC சரிபார்ப்பை முடிக்க வேண்டும்."
            ),
            "te": (
                "సాధ్యమైన కారణాలు:\n"
                "1. ఎంటర్ చేసిన కస్టమర్ ఖాతా సంఖ్య తప్పు.\n"
                "2. కస్టమర్ బ్యాంక్ ఖాతాకు ఆధార్ నంబర్ మ్యాప్ కాలేదు.\n"
                "3. ఆధార్ మ్యాప్ అయినప్పటికీ, బ్రాంచ్‌లో eKYC ధృవీకరణ పెండింగ్‌లో ఉంది.\n"
                "పరిష్కారం: కస్టమర్ బ్రాంచ్‌కు వెళ్లి ఆధార్ అప్‌డేట్ చేసి, Aadhaar eKYC పూర్తి చేయాలి."
            ),
            "hi": (
                "संभावित कारण:\n"
                "1. दर्ज किया गया ग्राहक खाता नंबर गलत है।\n"
                "2. ग्राहक के बैंक खाते में आधार नंबर लिंक नहीं है।\n"
                "3. आधार लिंक है, लेकिन ब्रांच में eKYC सत्यापन लंबित है।\n"
                "समाधान: ग्राहक को ब्रांच जाकर खाते में आधार अपडेट और Aadhaar eKYC पूरा करवाना होगा।"
            ),
        },
    },
    {
        "id": 19,
        "category": "transaction",
        "codes": ["59"],
        "display_code": "59",
        "title": "Suspected fraud (NPCI)",
        "error_en": "59: Suspected fraud",
        "keywords": [
            "59", "suspected fraud", "fraud", "npci", "l1 biometric",
            "fingerprint not properly captured",
            "ஃபிராட்", "பிங்கர்பிரிண்ட்", "ఫ్రాడ్", "ఫింగర్‌ప్రింట్", "फ्रॉड", "फिंगरप्रिंट",
        ],
        "solution": {
            "en": (
                "This error code is received from NPCI when the fingerprint is not properly captured by the scanner. As a fraud prevention measure, NPCI declines the transaction.\n"
                "Resolution: Use only L1 biometric scanners. Keep the fingerprint sensor clean and dust-free, and capture the fingerprint clearly. If this error continues, contact your biometric scanner provider."
            ),
            "ta": (
                "கைரேகை (fingerprint) சரியாகப் பதிவு செய்யப்படாவிட்டால் NPCI பரிவர்த்தனையை நிராகரிக்கும்.\n"
                "தீர்வு: L1 biometric scanner-ஐ மட்டுமே பயன்படுத்தவும். சென்சாரை சுத்தமாக வைத்திருந்து கைரேகையை தெளிவாக எடுக்கவும். தொடர்ந்து பிழை வந்தால் உங்கள் biometric scanner வழங்குநரைத் தொடர்பு கொள்ளவும்."
            ),
            "te": (
                "ఫింగర్‌ప్రింట్ సరిగ్గా క్యాప్చర్ కాకపోతే NPCI లావాదేవీని తిరస్కరిస్తుంది.\n"
                "పరిష్కారం: L1 బయోమెట్రిక్ స్కానర్ మాత్రమే ఉపయోగించండి. సెన్సార్‌ను దుమ్ము లేకుండా శుభ్రంగా ఉంచి వేలిముద్రను సరిగ్గా తీసుకోండి. సమస్య కొనసాగితే బయోమెట్రిక్ స్కానర్ ప్రొవైడర్‌ను సంప్రదించండి."
            ),
            "hi": (
                "जब फिंगरप्रिंट स्कैनर द्वारा ठीक से कैप्चर नहीं होता, तो धोखाधड़ी रोकने के लिए NPCI यह लेनदेन अस्वीकार कर देता है।\n"
                "समाधान: केवल L1 बायोमेट्रिक स्कैनर का उपयोग करें। सेंसर को साफ और धूल-मुक्त रखें और फिंगरप्रिंट सही से लें। लगातार समस्या आने पर बायोमेट्रिक स्कैनर प्रदाता से संपर्क करें।"
            ),
        },
    },
    {
        "id": 20,
        "category": "transaction",
        "codes": ["78"],
        "display_code": "78",
        "title": "Customer account AePS debit service is disabled",
        "error_en": "78: Customer account AEPS debit service is disabled",
        "keywords": [
            "78", "aeps debit service is disabled", "aeps disabled",
            "aeps debit", "startaeps", "77997 19408", "7799719408", "ai1",
            "ஏஇபிஎஸ்", "aeps ஆப்", "ఏఈపీఎస్", "एईपीएस", "आधार पेमेंट",
        ],
        "solution": {
            "en": (
                "AePS facility is disabled in the customer's account. Enable it using any of these 3 methods:\n"
                "1. Branch: Visit the linked branch to enable AePS.\n"
                "2. SMS Banking: Send from the registered mobile number: STARTAEPS <SPACE> LAST 4 DIGITS OF ACCOUNT NO. to 77997 19408.\n"
                "3. Mobile Banking (ai1): Log in to ai1, go to Accounts & Services, then select Aadhaar Enabled Payment System."
            ),
            "ta": (
                "வாடிக்கையாளரின் கணக்கில் AePS சேவை முடக்கப்பட்டுள்ளது. கீழ்க்கண்ட 3 வழிகளில் ஒன்றின் மூலம் இயக்கலாம்:\n"
                "1. கிளை (Branch): இணைக்கப்பட்ட கிளைக்குச் சென்று AePS-ஐ இயக்கவும்.\n"
                "2. SMS Banking: பதிவு செய்யப்பட்ட மொபைல் எண்ணிலிருந்து STARTAEPS இடைவெளி கணக்கு எண்ணின் கடைசி 4 இலக்கங்கள் என 77997 19408 என்ற எண்ணிற்கு அனுப்பவும்.\n"
                "3. Mobile Banking (ai1): ai1 ஆப்பில் லாகின் செய்து Accounts & Services, பின்னர் Aadhaar Enabled Payment System என்பதைத் தேர்ந்தெடுக்கவும்."
            ),
            "te": (
                "కస్టమర్ ఖాతాలో AePS సేవ ఆపివేయబడింది. ఈ 3 పద్ధతుల్లో ఏదో ఒకదాని ద్వారా ఆన్ చేయవచ్చు:\n"
                "1. బ్రాంచ్: లింక్ అయిన బ్రాంచ్‌కు వెళ్లి AePS ను ఎనేబుల్ చేయించుకోండి.\n"
                "2. SMS Banking: రిజిస్టర్డ్ మొబైల్ నంబర్ నుండి STARTAEPS స్పేస్ ఖాతా చివరి 4 అంకెలు అని 77997 19408 కు పంపండి.\n"
                "3. Mobile Banking (ai1): ai1 యాప్‌లో లాగిన్ చేసి Accounts & Services, ఆపై Aadhaar Enabled Payment System ఎంచుకోండి."
            ),
            "hi": (
                "ग्राहक के खाते में AePS सुविधा बंद है। इसे नीचे दिए 3 तरीकों में से किसी एक से चालू कर सकते हैं:\n"
                "1. ब्रांच: अपनी लिंक ब्रांच जाकर AePS चालू करवाएँ।\n"
                "2. SMS Banking: रजिस्टर्ड मोबाइल नंबर से STARTAEPS स्पेस खाता संख्या के आखिरी 4 अंक लिखकर 77997 19408 पर भेजें।\n"
                "3. Mobile Banking (ai1): ai1 ऐप में लॉगिन करें, Accounts & Services में जाएँ और Aadhaar Enabled Payment System चुनें।"
            ),
        },
    },
    {
        "id": 21,
        "category": "transaction",
        "codes": ["91"],
        "display_code": "91",
        "title": "Issuer is inoperative",
        "error_en": "91: Issuer is inoperative",
        "keywords": [
            "91", "issuer is inoperative", "issuer inoperative",
            "other bank services are down", "other bank down",
            "இஸ்யூவர்", "మరో బ్యాంక్ డౌన్", "दूसरा बैंक डाउन",
        ],
        "solution": {
            "en": "If this occurs during an AePS transaction for another bank, that bank's services are currently down. Please retry after some time.",
            "ta": "மற்ற வங்கிக்கான AePS பரிவர்த்தனையில் இந்தப் பிழை வந்தால், அந்த வங்கியின் சேவை தற்காலிகமாக செயல்படவில்லை என்று அர்த்தம். சிறிது நேரம் கழித்து மீண்டும் முயற்சிக்கவும்.",
            "te": "వేరే బ్యాంక్ AePS లావాదేవీలో ఈ లోపం వస్తే, ఆ బ్యాంక్ సేవలు ప్రస్తుతం పనిచేయడం లేదని అర్థం. కాసేపు ఆగి మళ్లీ ప్రయత్నించండి.",
            "hi": "अगर यह त्रुटि किसी दूसरे बैंक के AePS लेनदेन के दौरान आती है, तो उस बैंक की सेवाएँ अभी डाउन हैं। कृपया कुछ समय बाद फिर प्रयास करें।",
        },
    },
    {
        "id": 22,
        "category": "transaction",
        "codes": ["M4"],
        "display_code": "M4",
        "title": "NRE Account (M4)",
        "error_en": "NRE Account (M4)",
        "keywords": [
            "m4", "nre account", "nre", "product code type", "not allowed in bc channel",
            "என்ஆர்இ", "ఎన్ఆర్ఈ", "एनआरई",
        ],
        "solution": {
            "en": "This customer account product code type is not allowed in the BC Channel. Use an account with an allowed product code type to do the transaction.",
            "ta": "இந்த வகை கணக்கு (Product Code) BC சேனலில் அனுமதிக்கப்படவில்லை. அனுமதிக்கப்பட்ட கணக்கு எண்ணைப் பயன்படுத்தி பரிவர்த்தனை செய்யவும்.",
            "te": "ఈ ఖాతా Product Code రకం BC ఛానెల్‌లో అనుమతించబడదు. అనుమతించబడిన ఖాతా సంఖ్యతో లావాదేవీ చేయండి.",
            "hi": "यह खाता Product Code प्रकार BC चैनल में अनुमत नहीं है। लेनदेन के लिए अनुमत खाता नंबर का उपयोग करें।",
        },
    },
    {
        "id": 23,
        "category": "transaction",
        "codes": ["X7"],
        "display_code": "X7",
        "title": "Aadhaar Suspended (X7)",
        "error_en": "Aadhaar Suspended(X7)",
        "keywords": [
            "x7", "aadhaar suspended", "suspended by uidai", "uidai", "enrollment center",
            "ஆதார் சஸ்பெண்ட்", "ఆధార్ సస్పెండ్", "आधार सस्पेंड",
        ],
        "solution": {
            "en": "The customer's Aadhaar has been suspended by UIDAI. The customer must visit an Aadhaar enrollment center to resolve it.",
            "ta": "வாடிக்கையாளரின் ஆதார் எண் UIDAI-ஆல் தற்காலிகமாக நிறுத்தப்பட்டுள்ளது (suspended). வாடிக்கையாளர் ஆதார் பதிவு மையத்திற்கு (enrollment center) செல்ல வேண்டும்.",
            "te": "కస్టమర్ ఆధార్ UIDAI ద్వారా సస్పెండ్ చేయబడింది. దీని కోసం కస్టమర్ ఆధార్ ఎన్‌రోల్‌మెంట్ సెంటర్‌ను సందర్శించాలి.",
            "hi": "ग्राहक का आधार UIDAI द्वारा सस्पेंड कर दिया गया है। इसके लिए ग्राहक को आधार एनरोलमेंट सेंटर जाना होगा।",
        },
    },
    {
        "id": 24,
        "category": "transaction",
        "codes": ["51"],
        "display_code": "51",
        "title": "Insufficient funds",
        "error_en": "51: Insufficient funds",
        "keywords": [
            "51", "insufficient funds", "low balance", "no balance", "insufficient balance",
            "பேலன்ஸ்", "பணம் இல்லை", "బ్యాలెన్స్", "డబ్బులు లేవు", "बैलेंस", "पैसे नहीं", "अपर्याप्त",
        ],
        "solution": {
            "en": "The customer's or the BC Agent's account does not have sufficient balance to complete this transaction.",
            "ta": "வாடிக்கையாளர் அல்லது BC ஏஜென்ட்டின் கணக்கில் இந்தப் பரிவர்த்தனையைச் செய்யப் போதுமான இருப்பு (balance) இல்லை.",
            "te": "కస్టమర్ లేదా BC ఏజెంట్ ఖాతాలో ఈ లావాదేవీ చేయడానికి తగినంత బ్యాలెన్స్ లేదు.",
            "hi": "इस लेनदेन को पूरा करने के लिए ग्राहक या BC एजेंट के खाते में पर्याप्त बैलेंस नहीं है।",
        },
    },
    {
        "id": 25,
        "category": "transaction",
        "codes": ["UW"],
        "display_code": "UW",
        "title": "Daily transaction amount exceed limit",
        "error_en": "UW: Transaction amount exceed limit",
        "keywords": [
            "uw", "daily transaction limit", "daily limit", "next day",
            "amount exceed limit", "exceed limit",
            "தினசரி வரம்பு", "லிமிட்", "రోజువారీ పరిమితి", "లిమిట్", "दैनिक सीमा", "लिमिट",
        ],
        "solution": {
            "en": "The daily transaction limit in the customer's account has been reached. Advise the customer to retry the transaction the next day.",
            "ta": "வாடிக்கையாளர் கணக்கின் தினசரி பரிவர்த்தனை வரம்பு முடிந்துவிட்டது. அடுத்த நாள் மீண்டும் முயற்சிக்கும்படி வாடிக்கையாளரிடம் தெரிவிக்கவும்.",
            "te": "కస్టమర్ ఖాతాలో రోజువారీ లావాదేవీ పరిమితి ముగిసింది. మరుసటి రోజు మళ్లీ ప్రయత్నించాలని కస్టమర్‌కు తెలియజేయండి.",
            "hi": "ग्राहक के खाते की दैनिक लेनदेन सीमा पूरी हो चुकी है। ग्राहक को अगले दिन दोबारा प्रयास करने की सलाह दें।",
        },
    },
    # ------------------------------------------------------------------
    # (C) RD Service related errors (Sl No 26–36 in new PDF)
    # ------------------------------------------------------------------
    {
        "id": 26,
        "category": "rd_service",
        "codes": ["720"],
        "display_code": "720",
        "title": "Device not ready — connect scanner",
        "error_en": "Biometric 720: Device not ready -Pl connect Scanner!",
        "keywords": [
            "720", "device not ready", "pl connect scanner", "connect scanner",
            "initialize rd service", "rd service app",
            "ஸ்கேனர் ரெடி இல்லை", "స్కానర్ కనెక్ట్", "स्कैनर कनेक्ट",
        ],
        "solution": {
            "en": "First initialize the RD Service from the RD Service App. Once initialization succeeds, open the Canara Bank BC Application and retry.",
            "ta": "முதலில் RD Service ஆப்பிலிருந்து RD சேவையை initialize செய்யவும். அது வெற்றியடைந்த பின், Canara Bank BC ஆப்பை திறந்து பரிவர்த்தனை செய்யவும்.",
            "te": "ముందుగా RD Service యాప్ నుండి RD సేవను initialize చేయండి. initialization విజయవంతమైన తర్వాత Canara Bank BC యాప్ తెరిచి లావాదేవీ చేయండి.",
            "hi": "पहले RD Service ऐप से RD सर्विस को initialize करें। सफलतापूर्वक initialize होने के बाद Canara Bank BC ऐप खोलें और लेनदेन करें।",
        },
    },
    {
        "id": 27,
        "category": "rd_service",
        "codes": ["999"],
        "display_code": "999",
        "title": "Device integrity not passed",
        "error_en": "Biometric 999: Device integrity not passed so remove your Fingerprint sensor and plug it again.",
        "keywords": [
            "999", "device integrity not passed", "device integrity",
            "remove your fingerprint sensor", "plug it again", "integrity",
            "இன்டெக்ரிட்டி", "ఫింగర్‌ప్రింట్ సెన్సార్", "डिवाइस इंटीग्रिटी",
        ],
        "solution": {
            "en": (
                "Remove and plug in the fingerprint sensor again.\n"
                "During Aadhaar authentication, make sure the correct RD Service type is selected based on your Biometric Scanner model.\n"
                "If not resolved, the CBC must contact the respective RD Service support team."
            ),
            "ta": (
                "கைரேகை சென்சாரை கழற்றி மீண்டும் இணைக்கவும்.\n"
                "ஆதார் சரிபார்ப்பின் போது, உங்கள் Biometric Scanner மாடலுக்கு ஏற்ப சரியான RD Service வகையைத் தேர்ந்தெடுத்துள்ளீர்களா என்று உறுதிப்படுத்தவும்.\n"
                "பிரச்சனை தீரவில்லை என்றால், CBC சம்பந்தப்பட்ட RD Service சப்போர்ட் குழுவைத் தொடர்பு கொள்ள வேண்டும்."
            ),
            "te": (
                "ఫింగర్‌ప్రింట్ సెన్సార్‌ను తీసి మళ్లీ కనెక్ట్ చేయండి.\n"
                "ఆధార్ ధృవీకరణ సమయంలో, మీ Biometric Scanner మోడల్ ప్రకారం సరైన RD Service రకాన్ని ఎంచుకున్నారని నిర్ధారించుకోండి.\n"
                "సమస్య పరిష్కారం కాకపోతే, CBC సంబంధిత RD Service సపోర్ట్ టీమ్‌ను సంప్రదించాలి."
            ),
            "hi": (
                "फिंगरप्रिंट सेंसर को निकालकर दोबारा लगाएँ।\n"
                "आधार सत्यापन के समय सुनिश्चित करें कि आपने अपने Biometric Scanner मॉडल के अनुसार सही RD Service प्रकार चुना है।\n"
                "अगर समस्या हल नहीं होती है, तो CBC को संबंधित RD Service सपोर्ट टीम से संपर्क करना होगा।"
            ),
        },
    },
    {
        "id": 28,
        "category": "rd_service",
        "codes": ["403"],
        "display_code": "403",
        "title": "Remove fingerprint sensor and plug again",
        "error_en": "403: Please remove your Fingerprint sensor and plug it again.",
        "keywords": [
            "403", "please remove your fingerprint sensor", "plug it again",
            "replug sensor", "remove sensor",
        ],
        "solution": {
            "en": (
                "Remove and plug in the fingerprint sensor again.\n"
                "During Aadhaar authentication, make sure the correct RD Service type is selected based on your Biometric Scanner model.\n"
                "If not resolved, the CBC must contact the respective RD Service support team."
            ),
            "ta": (
                "கைரேகை சென்சாரை கழற்றி மீண்டும் இணைக்கவும்.\n"
                "ஆதார் சரிபார்ப்பின் போது, உங்கள் Biometric Scanner மாடலுக்கு ஏற்ப சரியான RD Service வகையைத் தேர்ந்தெடுத்துள்ளீர்களா என்று உறுதிப்படுத்தவும்.\n"
                "பிரச்சனை தீரவில்லை என்றால், CBC சம்பந்தப்பட்ட RD Service சப்போர்ட் குழுவைத் தொடர்பு கொள்ள வேண்டும்."
            ),
            "te": (
                "ఫింగర్‌ప్రింట్ సెన్సార్‌ను తీసి మళ్లీ కనెక్ట్ చేయండి.\n"
                "ఆధార్ ధృవీకరణ సమయంలో, మీ Biometric Scanner మోడల్ ప్రకారం సరైన RD Service రకాన్ని ఎంచుకున్నారని నిర్ధారించుకోండి.\n"
                "సమస్య పరిష్కారం కాకపోతే, CBC సంబంధిత RD Service సపోర్ట్ టీమ్‌ను సంప్రదించాలి."
            ),
            "hi": (
                "फिंगरप्रिंट सेंसर को निकालकर दोबारा लगाएँ।\n"
                "आधार सत्यापन के समय सुनिश्चित करें कि आपने अपने Biometric Scanner मॉडल के अनुसार सही RD Service प्रकार चुना है।\n"
                "अगर समस्या हल नहीं होती है, तो CBC को संबंधित RD Service सपोर्ट टीम से संपर्क करना होगा।"
            ),
        },
    },
    {
        "id": 29,
        "category": "rd_service",
        "codes": ["WI"],
        "display_code": "WI",
        "title": "Invalid mc code under Meta tag",
        "error_en": "WI : Invalid mc code under Meta tag",
        "keywords": [
            "wi", "invalid mc code", "mc code", "meta tag", "under meta tag",
        ],
        "solution": {
            "en": (
                "This error comes from the biometric scanner vendor's RD Service application.\n"
                "To resolve it, the CBC must contact the respective RD Service provider such as Evolute or Vriddhi."
            ),
            "ta": (
                "இந்தப் பிழை biometric scanner வழங்குநரின் RD Service ஆப்பில் வருகிறது.\n"
                "இதைச் சரிசெய்ய, Evolute அல்லது Vriddhi போன்ற சம்பந்தப்பட்ட RD Service வழங்குநரை CBC தொடர்பு கொள்ள வேண்டும்."
            ),
            "te": (
                "ఈ లోపం బయోమెట్రిక్ స్కానర్ వెండర్ యొక్క RD Service యాప్‌లో వస్తుంది.\n"
                "దీనిని పరిష్కరించడానికి CBC, Evolute లేదా Vriddhi వంటి సంబంధిత RD Service ప్రొవైడర్‌ను సంప్రదించాలి."
            ),
            "hi": (
                "यह त्रुटि बायोमेट्रिक स्कैनर वेंडर के RD Service ऐप से आती है।\n"
                "इसे हल करने के लिए CBC को Evolute या Vriddhi जैसे संबंधित RD Service प्रदाता से संपर्क करना होगा।"
            ),
        },
    },
    {
        "id": 30,
        "category": "rd_service",
        "codes": ["710"],
        "display_code": "710",
        "title": "Biometric device being used by another app",
        "error_en": "Biometric 710: Being used by another application",
        "keywords": [
            "710", "being used by another application", "another application", "device busy",
        ],
        "solution": {
            "en": (
                "This error comes from the biometric scanner vendor's RD Service application.\n"
                "To resolve it, the CBC must contact the respective RD Service provider such as Evolute or Vriddhi."
            ),
            "ta": (
                "இந்தப் பிழை biometric scanner வழங்குநரின் RD Service ஆப்பில் வருகிறது.\n"
                "இதைச் சரிசெய்ய, Evolute அல்லது Vriddhi போன்ற சம்பந்தப்பட்ட RD Service வழங்குநரை CBC தொடர்பு கொள்ள வேண்டும்."
            ),
            "te": (
                "ఈ లోపం బయోమెట్రిక్ స్కానర్ వెండర్ యొక్క RD Service యాప్‌లో వస్తుంది.\n"
                "దీనిని పరిష్కరించడానికి CBC, Evolute లేదా Vriddhi వంటి సంబంధిత RD Service ప్రొవైడర్‌ను సంప్రదించాలి."
            ),
            "hi": (
                "यह त्रुटि बायोमेट्रिक स्कैनर वेंडर के RD Service ऐप से आती है।\n"
                "इसे हल करने के लिए CBC को Evolute या Vriddhi जैसे संबंधित RD Service प्रदाता से संपर्क करना होगा।"
            ),
        },
    },
    {
        "id": 31,
        "category": "rd_service",
        "codes": ["REG_TOKEN"],
        "display_code": "REG TOKEN",
        "title": "Enter Valid Production Registration Token",
        "error_en": "Please Enter Valid Production Registration Token",
        "keywords": [
            "production registration token", "registration token",
            "valid production", "enter valid token", "token",
            "டோக்கன்", "టోకెన్", "टोकन",
        ],
        "solution": {
            "en": (
                "This error comes from the biometric scanner vendor's RD Service application.\n"
                "To resolve it, the CBC must contact the respective RD Service provider such as Evolute or Vriddhi."
            ),
            "ta": (
                "இந்தப் பிழை biometric scanner வழங்குநரின் RD Service ஆப்பில் வருகிறது.\n"
                "இதைச் சரிசெய்ய, Evolute அல்லது Vriddhi போன்ற சம்பந்தப்பட்ட RD Service வழங்குநரை CBC தொடர்பு கொள்ள வேண்டும்."
            ),
            "te": (
                "ఈ లోపం బయోమెట్రిక్ స్కానర్ వెండర్ యొక్క RD Service యాప్‌లో వస్తుంది.\n"
                "దీనిని పరిష్కరించడానికి CBC, Evolute లేదా Vriddhi వంటి సంబంధిత RD Service ప్రొవైడర్‌ను సంప్రదించాలి."
            ),
            "hi": (
                "यह त्रुटि बायोमेट्रिक स्कैनर वेंडर के RD Service ऐप से आती है।\n"
                "इसे हल करने के लिए CBC को Evolute या Vriddhi जैसे संबंधित RD Service प्रदाता से संपर्क करना होगा।"
            ),
        },
    },
    {
        "id": 32,
        "category": "rd_service",
        "codes": ["INVALID_PID"],
        "display_code": "PID DATA",
        "title": "Biometric: Invalid PID Data",
        "error_en": "Biometric :Invalid PID Data",
        "keywords": [
            "invalid pid data", "pid data", "biometric invalid pid", "pid",
        ],
        "solution": {
            "en": (
                "This error comes from the biometric scanner vendor's RD Service application.\n"
                "To resolve it, the CBC must contact the respective RD Service provider such as Evolute or Vriddhi."
            ),
            "ta": (
                "இந்தப் பிழை biometric scanner வழங்குநரின் RD Service ஆப்பில் வருகிறது.\n"
                "இதைச் சரிசெய்ய, Evolute அல்லது Vriddhi போன்ற சம்பந்தப்பட்ட RD Service வழங்குநரை CBC தொடர்பு கொள்ள வேண்டும்."
            ),
            "te": (
                "ఈ లోపం బయోమెట్రిక్ స్కానర్ వెండర్ యొక్క RD Service యాప్‌లో వస్తుంది.\n"
                "దీనిని పరిష్కరించడానికి CBC, Evolute లేదా Vriddhi వంటి సంబంధిత RD Service ప్రొవైడర్‌ను సంప్రదించాలి."
            ),
            "hi": (
                "यह त्रुटि बायोमेट्रिक स्कैनर वेंडर के RD Service ऐप से आती है।\n"
                "इसे हल करने के लिए CBC को Evolute या Vriddhi जैसे संबंधित RD Service प्रदाता से संपर्क करना होगा।"
            ),
        },
    },
    {
        "id": 33,
        "category": "rd_service",
        "codes": ["i305"],
        "display_code": "i305",
        "title": "Error getting Data from RD Service",
        "error_en": "Biometric i305:Error getting Data from RD Service",
        "keywords": [
            "i305", "i 305", "error getting data from rd service", "getting data from rd",
        ],
        "solution": {
            "en": (
                "This error comes from the biometric scanner vendor's RD Service application.\n"
                "To resolve it, the CBC must contact the respective RD Service provider such as Evolute or Vriddhi."
            ),
            "ta": (
                "இந்தப் பிழை biometric scanner வழங்குநரின் RD Service ஆப்பில் வருகிறது.\n"
                "இதைச் சரிசெய்ய, Evolute அல்லது Vriddhi போன்ற சம்பந்தப்பட்ட RD Service வழங்குநரை CBC தொடர்பு கொள்ள வேண்டும்."
            ),
            "te": (
                "ఈ లోపం బయోమెట్రిక్ స్కానర్ వెండర్ యొక్క RD Service యాప్‌లో వస్తుంది.\n"
                "దీనిని పరిష్కరించడానికి CBC, Evolute లేదా Vriddhi వంటి సంబంధిత RD Service ప్రొవైడర్‌ను సంప్రదించాలి."
            ),
            "hi": (
                "यह त्रुटि बायोमेट्रिक स्कैनर वेंडर के RD Service ऐप से आती है।\n"
                "इसे हल करने के लिए CBC को Evolute या Vriddhi जैसे संबंधित RD Service प्रदाता से संपर्क करना होगा।"
            ),
        },
    },
    {
        "id": 34,
        "category": "rd_service",
        "codes": ["999-200"],
        "display_code": "999-200",
        "title": "Internal error: device not connected to network",
        "error_en": "999-200 Internal error device is not connected to any network",
        "keywords": [
            "999-200", "999 200", "internal error device is not connected",
            "not connected to any network", "internal error",
        ],
        "solution": {
            "en": (
                "This error comes from the biometric scanner vendor's RD Service application.\n"
                "To resolve it, the CBC must contact the respective RD Service provider such as Evolute or Vriddhi."
            ),
            "ta": (
                "இந்தப் பிழை biometric scanner வழங்குநரின் RD Service ஆப்பில் வருகிறது.\n"
                "இதைச் சரிசெய்ய, Evolute அல்லது Vriddhi போன்ற சம்பந்தப்பட்ட RD Service வழங்குநரை CBC தொடர்பு கொள்ள வேண்டும்."
            ),
            "te": (
                "ఈ లోపం బయోమెట్రిక్ స్కానర్ వెండర్ యొక్క RD Service యాప్‌లో వస్తుంది.\n"
                "దీనిని పరిష్కరించడానికి CBC, Evolute లేదా Vriddhi వంటి సంబంధిత RD Service ప్రొవైడర్‌ను సంప్రదించాలి."
            ),
            "hi": (
                "यह त्रुटि बायोमेट्रिक स्कैनर वेंडर के RD Service ऐप से आती है।\n"
                "इसे हल करने के लिए CBC को Evolute या Vriddhi जैसे संबंधित RD Service प्रदाता से संपर्क करना होगा।"
            ),
        },
    },
    {
        "id": 35,
        "category": "rd_service",
        "codes": ["VU"],
        "display_code": "VU",
        "title": "Invalid Encryption of PID",
        "error_en": "VU-Invalid Encryption of PID",
        "keywords": [
            "vu", "vu-invalid", "invalid encryption of pid", "encryption of pid",
        ],
        "solution": {
            "en": (
                "This error comes from the biometric scanner vendor's RD Service application.\n"
                "To resolve it, the CBC must contact the respective RD Service provider such as Evolute or Vriddhi."
            ),
            "ta": (
                "இந்தப் பிழை biometric scanner வழங்குநரின் RD Service ஆப்பில் வருகிறது.\n"
                "இதைச் சரிசெய்ய, Evolute அல்லது Vriddhi போன்ற சம்பந்தப்பட்ட RD Service வழங்குநரை CBC தொடர்பு கொள்ள வேண்டும்."
            ),
            "te": (
                "ఈ లోపం బయోమెట్రిక్ స్కానర్ వెండర్ యొక్క RD Service యాప్‌లో వస్తుంది.\n"
                "దీనిని పరిష్కరించడానికి CBC, Evolute లేదా Vriddhi వంటి సంబంధిత RD Service ప్రొవైడర్‌ను సంప్రదించాలి."
            ),
            "hi": (
                "यह त्रुटि बायोमेट्रिक स्कैनर वेंडर के RD Service ऐप से आती है।\n"
                "इसे हल करने के लिए CBC को Evolute या Vriddhi जैसे संबंधित RD Service प्रदाता से संपर्क करना होगा।"
            ),
        },
    },
    {
        "id": 36,
        "category": "rd_service",
        "codes": ["DPID"],
        "display_code": "DPID",
        "title": "DPID is invalid / not in certification registry",
        "error_en": "DPID IS INVALID AND NOT PART OF CERTIFICATION REGISTRY",
        "keywords": [
            "dpid", "dpid is invalid", "not part of certification registry",
            "certification registry",
        ],
        "solution": {
            "en": (
                "This error comes from the biometric scanner vendor's RD Service application.\n"
                "To resolve it, the CBC must contact the respective RD Service provider such as Evolute or Vriddhi."
            ),
            "ta": (
                "இந்தப் பிழை biometric scanner வழங்குநரின் RD Service ஆப்பில் வருகிறது.\n"
                "இதைச் சரிசெய்ய, Evolute அல்லது Vriddhi போன்ற சம்பந்தப்பட்ட RD Service வழங்குநரை CBC தொடர்பு கொள்ள வேண்டும்."
            ),
            "te": (
                "ఈ లోపం బయోమెట్రిక్ స్కానర్ వెండర్ యొక్క RD Service యాప్‌లో వస్తుంది.\n"
                "దీనిని పరిష్కరించడానికి CBC, Evolute లేదా Vriddhi వంటి సంబంధిత RD Service ప్రొవైడర్‌ను సంప్రదించాలి."
            ),
            "hi": (
                "यह त्रुटि बायोमेट्रिक स्कैनर वेंडर के RD Service ऐप से आती है।\n"
                "इसे हल करने के लिए CBC को Evolute या Vriddhi जैसे संबंधित RD Service प्रदाता से संपर्क करना होगा।"
            ),
        },
    },
]

# Extend with all MDM / MaaS360, SOPs, KYC & Service Guides from CNB Technical Manual folder
from manuals_kb import EXTRA_CATEGORIES, EXTRA_ERRORS  # noqa: E402

CATEGORIES.update(EXTRA_CATEGORIES)
ERRORS.extend(EXTRA_ERRORS)
