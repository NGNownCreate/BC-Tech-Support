# -*- coding: utf-8 -*-
"""
MDM / MaaS360, SOPs, KYC & Service Manual Entries (Sl No 37–54).
Replaced strictly from: C:\\Users\\Gopi\\Downloads\\CNB USER MANUAL NEW ONE
Covers all 12 documents in the new folder alongside Common Errors codes.pdf (1–36).
"""

from __future__ import annotations

EXTRA_CATEGORIES = {
    "mdm_device": {
        "en": "MDM / MaaS360 & Device Setup",
        "ta": "MDM / MaaS360 & சாதன அமைப்பு",
        "te": "MDM / MaaS360 & డివైస్ సెటప్",
        "hi": "MDM / MaaS360 और डिवाइस सेटअप",
    },
    "sop_guides": {
        "en": "SOPs, KYC & Service Guides",
        "ta": "SOP, KYC & சேவை வழிகாட்டிகள்",
        "te": "SOPలు, KYC & సేవా మార్గదర్శకాలు",
        "hi": "SOP, KYC और सेवा गाइड",
    },
}

EXTRA_ERRORS = [
    # ------------------------------------------------------------------
    # (D) MDM / MaaS360 & Device Setup (Sl No 37–45)
    # Source: Revised BC Users TAB Enrollment SOP_2025-1.pdf
    # ------------------------------------------------------------------
    {
        "id": 37,
        "category": "mdm_device",
        "codes": ["OUT_OF_COMPLIANCE", "OOC"],
        "display_code": "COMPLIANCE",
        "title": "Device Out-of-Compliance & Passcode Policy",
        "error_en": "Device Out-of-Compliance alert in MaaS360 (Device Passcode Policy)",
        "keywords": [
            "out of compliance", "out-of-compliance", "compliance status",
            "change device passcode", "policy violation alert", "device passcode",
            "device is compliant", "90 days passcode", "screen lock pin",
            "கம்ப்ளையன்ஸ்", "பாஸ்கோடு", "కంప్లయన్స్", "పాస్‌కోడ్", "आउट ऑफ कंप्लायंस", "पासकोड",
        ],
        "solution": {
            "en": (
                "1. Open the MaaS360 app > Out of Compliance status > tap Change Device Passcode.\n"
                "2. Select Screen Lock Type: PIN and set & confirm a 4-digit PIN.\n"
                "3. Press Back and keep a stable internet connection for 15 to 30 minutes until status updates to Compliant.\n"
                "Policy reminders: Change your device passcode every 90 days. Never enter the wrong passcode more than 5 times (it wipes corporate data). Do not factory reset without EMM approval."
            ),
            "ta": (
                "1. MaaS360 ஆப்பில் Out of Compliance நிலையில் Change Device Passcode தட்டவும்.\n"
                "2. Screen Lock Type: PIN தேர்வு செய்து 4 இலக்க PIN அமைத்து உறுதிப்படுத்தவும்.\n"
                "3. நிலையான இணையத்தில் 15–30 நிமிடங்கள் காத்திருந்தால் Compliant என மாறும்.\n"
                "குறிப்பு: 90 நாட்களுக்கு ஒருமுறை passcode மாற்றவும். 5 முறைக்கு மேல் தவறாக உள்ளிட வேண்டாம்."
            ),
            "te": (
                "1. MaaS360 యాప్‌లో Out of Compliance వద్ద Change Device Passcode నొక్కండి.\n"
                "2. Screen Lock Type: PIN ఎంచుకుని 4 అంకెల PIN సెట్ చేసి నిర్ధారించండి.\n"
                "3. స్థిరమైన ఇంటర్నెట్‌లో 15–30 నిమిషాలు వేచి ఉంటే Compliant గా మారుతుంది.\n"
                "గమనిక: ప్రతి 90 రోజులకు పాస్‌కోడ్ మార్చండి. 5 సార్లకు మించి తప్పు PIN నమోదు చేయవద్దు."
            ),
            "hi": (
                "1. MaaS360 ऐप में Out of Compliance स्टेटस पर Change Device Passcode दबाएँ।\n"
                "2. Screen Lock Type: PIN चुनकर 4 अंकों का PIN सेट और कन्फर्म करें।\n"
                "3. स्थिर इंटरनेट पर 15–30 मिनट इंतज़ार करें जब तक स्थिति Compliant न हो जाए।\n"
                "नोट: हर 90 दिन में पासकोड बदलें। 5 बार से अधिक गलत पासकोड न डालें।"
            ),
        },
    },
    {
        "id": 38,
        "category": "mdm_device",
        "codes": ["MAAS360_PIN"],
        "display_code": "MAAS360 PIN",
        "title": "Enable / Forgot MaaS360 App Passcode",
        "error_en": "MaaS360 App Passcode Setup & Forgot Passcode",
        "keywords": [
            "maas360 passcode", "maas360 app pin", "enable passcode",
            "forgot maas360 passcode", "passcode enabled",
            "ஆப் பாஸ்கோடு", "యాప్ పాస్‌కోడ్", "ऐप पासकोड",
        ],
        "solution": {
            "en": (
                "To set the MaaS360 app passcode: Once device is Compliant, go to Settings > Passcode in MaaS360, enter a 4-digit passcode, and confirm it.\n"
                "If forgotten: Tap 'Forgot Passcode' and reset using your username and password.\n"
                "Important: The EMM Support Team cannot reset the MaaS360 app passcode for you."
            ),
            "ta": (
                "MaaS360 ஆப் passcode அமைக்க: சாதனம் Compliant ஆன பின் Settings > Passcode சென்று 4 இலக்க passcode அமைத்து உறுதிப்படுத்தவும்.\n"
                "மறந்தால்: 'Forgot Passcode' கிளிக் செய்து username மற்றும் password மூலம் நீங்களே reset செய்யவும். EMM குழுவால் இதை reset செய்ய முடியாது."
            ),
            "te": (
                "MaaS360 యాప్ passcode సెట్ చేయడానికి: డివైస్ Compliant అయిన తర్వాత Settings > Passcode లో 4 అంకెల passcode సెట్ చేసి నిర్ధారించండి.\n"
                "మర్చిపోతే: 'Forgot Passcode' నొక్కి మీ username మరియు password తో రీసెట్ చేయండి. EMM టీమ్ దీన్ని రీసెట్ చేయలేదు."
            ),
            "hi": (
                "MaaS360 ऐप passcode सेट करने के लिए: डिवाइस Compliant होने पर Settings > Passcode में 4 अंकों का पासकोड सेट व कन्फर्म करें।\n"
                "भूलने पर: 'Forgot Passcode' पर क्लिक कर अपने username व password से रीसेट करें। EMM टीम ऐप पासकोड रीसेट नहीं कर सकती।"
            ),
        },
    },
    {
        "id": 39,
        "category": "mdm_device",
        "codes": ["ENROLLCB", "MDM_ENROLL"],
        "display_code": "MDM ENROLL",
        "title": "Revised BC Tablet Enrollment SOP (2025, Android 13+)",
        "error_en": "Revised BC Users TAB Enrollment SOP_2025-1 (Android 13.0 and above)",
        "keywords": [
            "mdm enrollment", "emm enrollment", "enrollcb", "gbfi", "kiosk mode",
            "welcome screen tap 6 times", "qr code enrollment", "bsnl network",
            "bc launcher", "corporate identifier", "tablet setup", "revised enrollment",
            "டேப்லெட் செட்டப்", "என்ரோல்மென்ட்", "టాబ్లెట్ సెటప్", "ఎన్‌రోల్‌మెంట్", "टैबलेट सेटअप", "एनरोलमेंट",
        ],
        "solution": {
            "en": (
                "1. Start on the tablet Welcome Screen (Android 13+ required) and tap 6 times to open the QR scanner.\n"
                "2. Scan the enrollment QR code and connect to a stable Wi-Fi (avoid BSNL network during enrollment).\n"
                "3. Enter valid email ID and Corporate ID: enrollcb.\n"
                "4. Enter Username as your TID (example: t1234567, no @domain) and select Ownership: Corporate.\n"
                "5. Enter TID password, select Group: GBFI, accept Terms & Google Services.\n"
                "6. Keep internet ON for 30 minutes, set device & MaaS360 PINs, and wait 15–30 min for Kiosk Mode (BC Launcher policy). If not enabled after 2 hours, contact EMM Support."
            ),
            "ta": (
                "1. Android 13+ TAB Welcome Screen-ல் 6 முறை தட்டி QR scanner திறக்கவும்.\n"
                "2. QR கோடை ஸ்கேன் செய்து நிலையான Wi-Fi-ல் இணைக்கவும் (BSNL தவிர்க்கவும்).\n"
                "3. Email ID மற்றும் Corporate ID: enrollcb உள்ளிடவும்.\n"
                "4. Username-ல் TID (உதா: t1234567) மற்றும் Ownership: Corporate தேர்வு செய்யவும்.\n"
                "5. Password உள்ளிட்டு Group: GBFI தேர்வு செய்து விதிமுறைகளை ஏற்கவும்.\n"
                "6. 30 நிமிடங்கள் இணையத்தில் வைத்து PIN அமைக்கவும். 15–30 நிமிடங்களில் Kiosk Mode (BC Launcher) இயக்கப்படும். 2 மணிநேரத்திற்குப் பிறகும் ஆகவில்லை என்றால் EMM Support-ஐ தொடர்பு கொள்ளவும்."
            ),
            "te": (
                "1. Android 13+ TAB Welcome Screen పై 6 సార్లు నొక్కి QR స్కానర్ తెరవండి.\n"
                "2. QR కోడ్ స్కాన్ చేసి స్థిరమైన Wi-Fi కి కనెక్ట్ చేయండి (BSNL వాడకండి).\n"
                "3. Email ID మరియు Corporate ID: enrollcb ఎంటర్ చేయండి.\n"
                "4. Username గా మీ TID (ఉదా: t1234567) ఎంటర్ చేసి Ownership: Corporate ఎంచుకోండి.\n"
                "5. Password ఇచ్చి Group: GBFI ఎంచుకుని నిబంధనలను అంగీకరించండి.\n"
                "6. 30 నిమిషాలు ఇంటర్నెట్ ఆన్‌లో ఉంచి PIN సెట్ చేయండి. 15–30 నిమిషాల్లో Kiosk Mode (BC Launcher) వస్తుంది."
            ),
            "hi": (
                "1. Android 13+ TAB के Welcome Screen पर 6 बार टैप करके QR स्कैनर खोलें।\n"
                "2. QR कोड स्कैन करें और स्थिर Wi-Fi से कनेक्ट करें (BSNL नेटवर्क से बचें)।\n"
                "3. Email ID और Corporate ID: enrollcb दर्ज करें।\n"
                "4. Username में अपना TID (जैसे t1234567) और Ownership: Corporate चुनें।\n"
                "5. Password डालें, Group: GBFI चुनें और शर्तें स्वीकार करें।\n"
                "6. 30 मिनट इंटरनेट चालू रखकर PIN सेट करें। 15–30 मिनट में Kiosk Mode (BC Launcher) सक्रिय होगा।"
            ),
        },
    },
    {
        "id": 40,
        "category": "mdm_device",
        "codes": ["EXCEEDED_DEVICES"],
        "display_code": "MAX DEVICES",
        "title": "Exceeded the number of allowed devices",
        "error_en": "You have already exceeded the number of allowed devices",
        "keywords": [
            "exceeded the number of allowed devices", "allowed devices",
            "old device enrolled", "already enrolled under tid", "whatsapp group before enrolling",
        ],
        "solution": {
            "en": (
                "An old device is already enrolled under your TID.\n"
                "Before enrolling a new device, message the official WhatsApp group to check and remove any existing device under your TID. Proceed only after confirmation."
            ),
            "ta": (
                "உங்கள் TID கீழ் ஏற்கனவே பழைய சாதனம் இணைக்கப்பட்டுள்ளது.\n"
                "புதிய சாதனத்தை இணைக்கும் முன் அதிகாரப்பூர்வ WhatsApp குழுவில் தகவல் தெரிவித்து பழைய சாதனத்தை நீக்கி உறுதிப்படுத்திய பின்னரே enrollment செய்யவும்."
            ),
            "te": (
                "మీ TID కింద ఇప్పటికే పాత డివైస్ ఎన్‌రోల్ అయి ఉంది.\n"
                "కొత్త డివైస్ ఎన్‌రోల్ చేసే ముందు అధికారిక WhatsApp గ్రూప్‌లో తెలియజేసి పాత డివైస్ తొలగించబడిందని నిర్ధారించుకోండి."
            ),
            "hi": (
                "आपके TID के अंतर्गत पहले से कोई पुराना डिवाइस एनरोल है।\n"
                "नया डिवाइस एनरोल करने से पहले आधिकारिक WhatsApp ग्रुप में संदेश भेजकर पुराना डिवाइस हटवाएँ और पुष्टि के बाद ही एनरोल करें।"
            ),
        },
    },
    {
        "id": 41,
        "category": "mdm_device",
        "codes": ["ENROLL_RESTRICTED"],
        "display_code": "NON-COMPLY",
        "title": "Device enrollment restricted due to non-compliance",
        "error_en": "Device enrollment restricted due to non-compliance with enrollment rules",
        "keywords": [
            "device enrollment restricted", "non-compliance with enrollment rules",
            "enrollment rules", "wrong group", "select gbfi",
        ],
        "solution": {
            "en": (
                "Select only the 'GBFI' group during enrollment.\n"
                "Tap Back, select 'GBFI', and tap Continue. If the error still appears, contact EMM Support at emmsupport@canarabank.com."
            ),
            "ta": (
                "Enrollment-ன் போது 'GBFI' group-ஐ மட்டுமே தேர்வு செய்யவும்.\n"
                "Back சென்று 'GBFI' தேர்வு செய்து Continue கிளிக் செய்யவும். தொடர்ந்தால் emmsupport@canarabank.com-ஐ தொடர்பு கொள்ளவும்."
            ),
            "te": (
                "ఎన్‌రోల్‌మెంట్ సమయంలో 'GBFI' group మాత్రమే ఎంచుకోండి.\n"
                "Back కు వెళ్లి 'GBFI' ఎంచుకుని Continue నొక్కండి. కొనసాగితే emmsupport@canarabank.com ను సంప్రదించండి."
            ),
            "hi": (
                "एनरोलमेंट के समय केवल 'GBFI' ग्रुप चुनें।\n"
                "Back जाकर 'GBFI' चुनें और Continue दबाएँ। समस्या बनी रहे तो emmsupport@canarabank.com पर संपर्क करें।"
            ),
        },
    },
    {
        "id": 42,
        "category": "mdm_device",
        "codes": ["AUTH_FAILED"],
        "display_code": "AUTH FAILED",
        "title": "Authentication failed / Invalid credentials",
        "error_en": "Authentication failed. Please enter valid credentials / Invalid Credentials",
        "keywords": [
            "authentication failed", "please enter valid credentials",
            "invalid credentials", "wrong password", "tid password", "password reset",
        ],
        "solution": {
            "en": (
                "Verify you entered only your TID (example: t1234567, without @email domain) and the correct password.\n"
                "If unsure or locked out, contact your Corporate BC, BC Section, or EMM Support to reset your password and retry."
            ),
            "ta": (
                "Username-ல் உங்கள் TID (உதா: t1234567, @domain இல்லாமல்) மற்றும் சரியான password உள்ளிட்டுள்ளீர்களா என்று சரிபார்க்கவும்.\n"
                "Password மறந்தால் Corporate BC, BC Section அல்லது EMM Support-ஐ தொடர்பு கொள்ளவும்."
            ),
            "te": (
                "Username లో మీ TID (ఉదా: t1234567, @domain లేకుండా) మరియు సరైన password ఎంటర్ చేశారో తనిఖీ చేయండి.\n"
                "మర్చిపోతే Corporate BC, BC Section లేదా EMM Support ను సంప్రదించండి."
            ),
            "hi": (
                "जाँचें कि आपने Username में केवल अपना TID (जैसे t1234567, बिना @domain) और सही पासवर्ड डाला है।\n"
                "पासवर्ड भूलने पर Corporate BC, BC Section या EMM Support से संपर्क कर रीसेट करवाएँ।"
            ),
        },
    },
    {
        "id": 43,
        "category": "mdm_device",
        "codes": ["DATA_WIPED"],
        "display_code": "PIN WIPED",
        "title": "Too many incorrect passcode attempts / Corporate Data wiped",
        "error_en": "Too many incorrect passcode attempts. Corporate Data wiped",
        "keywords": [
            "too many incorrect passcode", "corporate data wiped", "wrong passcode 5 times",
            "forgot device passcode", "hard reset passcode",
        ],
        "solution": {
            "en": (
                "Do not enter incorrect screen lock passcodes more than 5 times — it wipes corporate data and removes bank apps.\n"
                "If forgotten, keep the device connected to the internet and contact EMM Support to reset it remotely (otherwise a hard reset is required after EMM approval)."
            ),
            "ta": (
                "தவறான screen lock passcode-ஐ 5 முறைக்கு மேல் உள்ளிட வேண்டாம் — அது corporate data மற்றும் வங்கி ஆப்களை அழித்துவிடும்.\n"
                "மறந்தால் சாதனத்தை இணையத்தில் இணைத்து EMM Support-ஐ தொடர்பு கொள்ளவும்."
            ),
            "te": (
                "తప్పు screen lock passcode ను 5 సార్లకు మించి ఎంటర్ చేయకండి — దీనివల్ల corporate data మరియు బ్యాంక్ యాప్‌లు డిలీట్ అవుతాయి.\n"
                "మర్చిపోతే డివైస్‌ను ఇంటర్నెట్‌లో ఉంచి EMM Support ను సంప్రదించండి."
            ),
            "hi": (
                "गलत screen lock passcode 5 बार से अधिक न डालें — इससे corporate data और बैंक ऐप हट जाते हैं।\n"
                "पासकोड भूलने पर डिवाइस को इंटरनेट से कनेक्ट रखकर EMM Support से संपर्क करें।"
            ),
        },
    },
    {
        "id": 44,
        "category": "mdm_device",
        "codes": ["INACTIVE_30D"],
        "display_code": "30+ DAYS MDM",
        "title": "Version mismatch — device inactive 30+ days in MDM",
        "error_en": "Canara Bank BC Application Version Mismatch (Device inactive over 30 days)",
        "keywords": [
            "30 days", "inactive 30", "last report time", "removed from mdm",
            "7-14 days", "my device last report", "re-enroll after 30 days",
        ],
        "solution": {
            "en": (
                "Open MaaS360 > Settings > My Device and check Last Report Time:\n"
                "1. Within 7 to 14 days: Connect to stable internet and wait for app updates to sync.\n"
                "2. Older than 30 days: Device is removed from MDM as per bank policy. Get EMM Support approval, hard reset, and re-enroll the device."
            ),
            "ta": (
                "MaaS360 > Settings > My Device சென்று Last Report Time பார்க்கவும்:\n"
                "1. 7–14 நாட்களுக்குள்: இணையத்தில் இணைத்து அப்டேட் sync ஆகும் வரை காத்திருக்கவும்.\n"
                "2. 30 நாட்களுக்கு மேல்: EMM அனுமதி பெற்று hard reset செய்து மீண்டும் enroll செய்யவும்."
            ),
            "te": (
                "MaaS360 > Settings > My Device లో Last Report Time చూడండి:\n"
                "1. 7–14 రోజులలోపు: ఇంటర్నెట్‌కు కనెక్ట్ చేసి సింక్ అయ్యే వరకు వేచి ఉండండి.\n"
                "2. 30 రోజులకు పైగా: EMM అనుమతితో hard reset చేసి మళ్లీ ఎన్‌రోల్ చేయండి."
            ),
            "hi": (
                "MaaS360 > Settings > My Device में Last Report Time देखें:\n"
                "1. 7–14 दिनों के भीतर: स्थिर इंटरनेट से जोड़ें और अपडेट सिंक होने दें।\n"
                "2. 30 दिन से पुराना: EMM अनुमति लेकर हार्ड रीसेट करें और दोबारा एनरोल करें।"
            ),
        },
    },
    {
        "id": 45,
        "category": "mdm_device",
        "codes": ["BT_PASSKEY"],
        "display_code": "BT PASSKEY",
        "title": "Incorrect PIN or Passkey — Bluetooth could not pair",
        "error_en": "Incorrect PIN or Passkey — Could Not Pair",
        "keywords": [
            "incorrect pin or passkey", "could not pair", "passkey",
            "bluetooth already paired with another device", "reset bluetooth device",
        ],
        "solution": {
            "en": (
                "This usually means the Bluetooth device is already paired with another device. Note: this is not blocked by MDM.\n"
                "Reset your Bluetooth device and pair it again from your tablet."
            ),
            "ta": (
                "Bluetooth சாதனம் வேறொரு சாதனத்துடன் இணைக்கப்பட்டிருக்கலாம். இது MDM-ஆல் தடுக்கப்படவில்லை.\n"
                "Bluetooth சாதனத்தை reset செய்து உங்கள் TAB-லிருந்து மீண்டும் pair செய்யவும்."
            ),
            "te": (
                "Bluetooth డివైస్ ఇప్పటికే వేరే డివైస్‌తో pair అయి ఉండవచ్చు. ఇది MDM ద్వారా బ్లాక్ చేయబడలేదు.\n"
                "Bluetooth డివైస్‌ను రీసెట్ చేసి TAB నుండి మళ్లీ pair చేయండి."
            ),
            "hi": (
                "Bluetooth डिवाइस पहले से किसी दूसरे डिवाइस से pair हो सकता है। यह MDM द्वारा ब्लॉक नहीं है।\n"
                "Bluetooth डिवाइस रीसेट करें और टैबलेट से फिर pair करें।"
            ),
        },
    },

    # ------------------------------------------------------------------
    # (E) SOPs, KYC & Service Guides (Sl No 46–54)
    # ------------------------------------------------------------------
    {
        "id": 46,
        "category": "sop_guides",
        "codes": ["DMT", "TPD_REG"],
        "display_code": "DMT / TPD",
        "title": "Customer Not Registered (DMT / TPD / AePS Off-us)",
        "error_en": "CUSTOMER IS NOT REGISTERED, KINDLY REGISTER YOURSELF TO AVAIL THIS SERVICE",
        "keywords": [
            "customer is not registered", "kindly register yourself", "dmt",
            "domestic money transfer", "tpd", "third party deposit",
            "ovd document", "update remitter mobile", "remitter registration",
            "டிபிடி", "டிஎம்டி", "టిపిడి", "डीएमटी", "टीपीडी", "रजिस्टर्ड नहीं",
        ],
        "solution": {
            "en": (
                "As per RBI rules, one-time customer registration is mandatory before AePS Off-us Cash Deposit/Withdrawal or Third Party Deposit (TPD):\n"
                "1. Click OK on the pop-up message to open the registration screen.\n"
                "2. Enter Aadhaar Number, Name, Address, Mobile Number, OVD Type, OVD Number, and capture OVD document photo.\n"
                "3. Accept consent, submit, verify Mobile OTP, and complete Aadhaar biometric authentication.\n"
                "4. Return to TPD / AePS Off-us and click Verify ('Aadhaar Registered'), then complete the transaction.\n"
                "To update the mobile number later, use 'Update Remitter Mobile Number'."
            ),
            "ta": (
                "RBI விதிப்படி, AePS Off-us அல்லது Third Party Deposit (TPD) செய்வதற்கு முன் ஒருமுறை வாடிக்கையாளர் பதிவு அவசியம்:\n"
                "1. Pop-up-ல் OK கிளிக் செய்து பதிவுப் பக்கத்தைத் திறக்கவும்.\n"
                "2. Aadhaar எண், பெயர், முகவரி, மொபைல் எண், OVD வகை, எண் மற்றும் புகைப்படம் எடுக்கவும்.\n"
                "3. Consent ஏற்று Submit செய்து, Mobile OTP மற்றும் கைரேகை சரிபார்ப்பை முடிக்கவும்.\n"
                "4. மீண்டும் TPD / AePS சென்று Verify கிளிக் செய்து பரிவர்த்தனை செய்யவும்."
            ),
            "te": (
                "RBI నియమాల ప్రకారం AePS Off-us లేదా Third Party Deposit (TPD) కు ముందు ఒకసారి కస్టమర్ రిజిస్ట్రేషన్ తప్పనిసరి:\n"
                "1. Pop-up పై OK క్లిక్ చేసి రిజిస్ట్రేషన్ స్క్రీన్ తెరవండి.\n"
                "2. Aadhaar నంబర్, పేరు, చిరునామా, మొబైల్ నంబర్, OVD రకం, నంబర్ మరియు ఫోటో క్యాప్చర్ చేయండి.\n"
                "3. Consent అంగీకరించి Submit చేసి Mobile OTP మరియు బయోమెట్రిక్ ధృవీకరణ పూర్తి చేయండి.\n"
                "4. మళ్లీ TPD / AePS కి వెళ్లి Verify నొక్కి లావాదేవీ పూర్తి చేయండి."
            ),
            "hi": (
                "RBI नियमों के अनुसार AePS Off-us या Third Party Deposit (TPD) से पहले एक बार ग्राहक पंजीकरण अनिवार्य है:\n"
                "1. पॉप-अप पर OK क्लिक करके पंजीकरण स्क्रीन खोलें।\n"
                "2. आधार नंबर, नाम, पता, मोबाइल नंबर, OVD प्रकार, नंबर और फोटो कैप्चर करें।\n"
                "3. Consent स्वीकार कर Submit करें, Mobile OTP और बायोमेट्रिक सत्यापन पूरा करें।\n"
                "4. वापस TPD / AePS पर जाकर Verify दबाएँ ('Aadhaar Registered') और लेनदेन करें।"
            ),
        },
    },
    {
        "id": 47,
        "category": "sop_guides",
        "codes": ["REKYC", "RE-KYC"],
        "display_code": "RE-KYC",
        "title": "Customer Re-KYC through BC Terminal (Updated SOP)",
        "error_en": "SOP REKYC UPDATED: All SB Individual Accounts & NSDL PAN Validation",
        "keywords": [
            "re-kyc", "rekyc", "sb individual", "category 3 low risk",
            "ckyc", "nsdl", "re-kyc due date", "customer rekyc",
            "ரீகேஒய்சி", "రీకెవైసి", "रीकेवाईसी", "री-केवाईसी",
        ],
        "solution": {
            "en": (
                "1. Select Re-KYC, enter customer Aadhaar number, give consent, and authenticate using finger or face.\n"
                "2. System validates 5 updated rules: all SB individual accounts & category 3 (low risk), Re-KYC already due or due within 1 year, registered mobile number, updated CKYC, and PAN validation with NSDL (if present in CBS).\n"
                "3. Verify displayed customer details and check the consent box (if incorrect, customer must visit the branch).\n"
                "4. On completion, the customer receives confirmation SMS: 'Dear Customer your Re-KYC has been completed successfully - Canara Bank'."
            ),
            "ta": (
                "1. Re-KYC தேர்வு செய்து ஆதார் எண், consent கொடுத்து கைரேகை அல்லது முக சரிபார்ப்பு செய்யவும்.\n"
                "2. 5 புதிய விதிகள் சரிபார்க்கப்படும்: அனைத்து SB individual கணக்குகள் & category 3 (low risk), Re-KYC நிலுவை/1 ஆண்டிற்குள், பதிவு செய்யப்பட்ட மொபைல் எண், updated CKYC, மற்றும் NSDL PAN சரிபார்ப்பு.\n"
                "3. விவரங்களைச் சரிபார்த்து consent box டிக் செய்யவும் (தவறாக இருந்தால் கிளைக்குச் செல்லவும்).\n"
                "4. முடிந்ததும் வாடிக்கையாளருக்கு Re-KYC வெற்றி SMS வரும்."
            ),
            "te": (
                "1. Re-KYC ఎంచుకుని ఆధార్ నంబర్, consent ఇచ్చి వేలిముద్ర లేదా ఫేస్ ధృవీకరణ చేయండి.\n"
                "2. 5 కొత్త నియమాలు తనిఖీ అవుతాయి: అన్ని SB individual ఖాతాలు & category 3 (low risk), Re-KYC డ్యూ/1 ఏడాదిలోపు, రిజిస్టర్డ్ మొబైల్ నంబర్, updated CKYC, మరియు NSDL PAN ధృవీకరణ.\n"
                "3. వివరాలు సరిచూసి consent box ఎంచుకోండి (తప్పుగా ఉంటే బ్రాంచ్‌కు వెళ్లాలి).\n"
                "4. పూర్తయ్యాక కస్టమర్‌కు Re-KYC కన్ఫర్మేషన్ SMS వస్తుంది."
            ),
            "hi": (
                "1. Re-KYC चुनें, आधार नंबर व consent देकर फिंगर या फेस ऑथेंटिकेशन करें।\n"
                "2. सिस्टम 5 अपडेटेड नियम जाँचता है: सभी SB individual खाते व category 3 (low risk), Re-KYC ड्यू या 1 साल के अंदर, रजिस्टर्ड मोबाइल नंबर, अपडेटेड CKYC, और NSDL से PAN सत्यापन।\n"
                "3. ग्राहक विवरण जाँचकर consent बॉक्स चुनें (गलत होने पर ब्रांच जाएँ)।\n"
                "4. पूरा होने पर ग्राहक को 'Dear Customer your Re-KYC has been completed successfully - Canara Bank' SMS मिलेगा।"
            ),
        },
    },
    {
        "id": 48,
        "category": "sop_guides",
        "codes": ["BC_EKYC"],
        "display_code": "BC E-KYC",
        "title": "Periodic KYC of BC Agent (11-Month Renewal)",
        "error_en": "Do Re-KYC — Periodic Due Diligence of AePS Touchpoint Operators (11 months)",
        "keywords": [
            "bc e-kyc", "bc ekyc", "do re-kyc", "11 months", "periodic kyc",
            "touchpoint operator", "face authentication bc", "bc kyc renewal",
        ],
        "solution": {
            "en": (
                "As per RBI directions, after 11 months from your last e-KYC date, a login pop-up appears:\n"
                "1. Tap 'Do Re-KYC' on the notification pop-up.\n"
                "2. Verify your displayed BC agent details.\n"
                "3. Complete Biometric or Face Authentication and click Submit.\n"
                "4. A confirmation screen and SMS to your registered mobile number will confirm completion."
            ),
            "ta": (
                "RBI வழிகாட்டுதலின்படி கடைசி e-KYC தேதியிலிருந்து 11 மாதங்களுக்குப் பிறகு லாகின் pop-up வரும்:\n"
                "1. 'Do Re-KYC' தேர்வு செய்யவும்.\n"
                "2. உங்கள் விவரங்களைச் சரிபார்க்கவும்.\n"
                "3. Biometric அல்லது Face Authentication முடித்து Submit கிளிக் செய்யவும்.\n"
                "4. உறுதிப்படுத்தல் செய்தியும் SMS-உம் வரும்."
            ),
            "te": (
                "RBI మార్గదర్శకాల ప్రకారం గత e-KYC నుండి 11 నెలల తర్వాత లాగిన్ pop-up వస్తుంది:\n"
                "1. 'Do Re-KYC' ఎంచుకోండి.\n"
                "2. మీ వివరాలను నిర్ధారించుకోండి.\n"
                "3. Biometric లేదా Face Authentication పూర్తి చేసి Submit నొక్కండి.\n"
                "4. నిర్ధారణ స్క్రీన్ మరియు SMS వస్తుంది."
            ),
            "hi": (
                "RBI निर्देशों के अनुसार पिछली e-KYC के 11 महीने बाद लॉगिन पॉप-अप आएगा:\n"
                "1. पॉप-अप में 'Do Re-KYC' चुनें।\n"
                "2. अपनी जानकारी जाँचें।\n"
                "3. Biometric या Face Authentication पूरा करके Submit दबाएँ।\n"
                "4. स्क्रीन पर कन्फर्मेशन और रजिस्टर्ड मोबाइल पर SMS प्राप्त होगा।"
            ),
        },
    },
    {
        "id": 49,
        "category": "sop_guides",
        "codes": ["AGENT_BLOCKED", "INACTIVITY_BLOCK"],
        "display_code": "ID BLOCKED",
        "title": "Your agent ID is blocked due to inactivity (Annexure II)",
        "error_en": "Your agent ID is blocked due to inactivity (3 months inactive)",
        "keywords": [
            "your agent id is blocked due to inactivity", "agent id is blocked",
            "blocked due to inactivity", "30 days 60 days 90 days", "3 months inactive",
            "annexure ii", "due diligence inactive", "onboarding portal unblock",
            "90 days inactive", "inactive bc",
        ],
        "solution": {
            "en": (
                "If a BC agent performs no biometric/face-auth transactions for 3 continuous months, login access is blocked (after SMS warnings at 30, 60, and 90 days).\n"
                "To unblock:\n"
                "1. Visit your linked branch and submit KYC documents: Aadhaar, PAN, and Photo.\n"
                "2. The branch verifies them and forwards Annexure I to BC Section, FI Vertical, LB & FI Wing.\n"
                "3. After maker and checker approval in the Onboarding Portal, your Agent ID is unblocked and you will receive a confirmation SMS."
            ),
            "ta": (
                "தொடர்ந்து 3 மாதங்கள் பரிவர்த்தனை செய்யாவிட்டால் (30, 60, 90 நாள் SMS எச்சரிக்கைக்குப் பிறகு) Agent ID block செய்யப்படும்.\n"
                "Unblock செய்ய:\n"
                "1. இணைக்கப்பட்ட கிளைக்குச் சென்று Aadhaar, PAN, Photo சமர்ப்பிக்கவும்.\n"
                "2. கிளை சரிபார்த்து Annexure I-ஐ BC Section, FI Vertical, LB & FI Wing-க்கு அனுப்பும்.\n"
                "3. Maker/Checker ஒப்புதலுக்குப் பிறகு ID திறக்கப்பட்டு SMS வரும்."
            ),
            "te": (
                "వరుసగా 3 నెలలు లావాదేవీలు చేయకపోతే (30, 60, 90 రోజుల SMS తర్వాత) Agent ID బ్లాక్ అవుతుంది.\n"
                "అన్‌బ్లాక్ చేయడానికి:\n"
                "1. లింక్ అయిన బ్రాంచ్‌కు వెళ్లి Aadhaar, PAN, Photo సమర్పించండి.\n"
                "2. బ్రాంచ్ పరిశీలించి Annexure I ను BC Section, FI Vertical, LB & FI Wing కు పంపుతుంది.\n"
                "3. Maker/Checker ఆమోదం తర్వాత ID అన్‌బ్లాక్ అయి SMS వస్తుంది."
            ),
            "hi": (
                "लगातार 3 महीने कोई लेनदेन न करने पर (30, 60 और 90 दिन के SMS के बाद) Agent ID ब्लॉक हो जाता है।\n"
                "अनब्लॉक कराने के लिए:\n"
                "1. लिंक ब्रांच जाकर Aadhaar, PAN और Photo जमा करें।\n"
                "2. ब्रांच सत्यापित कर Annexure I को BC Section, FI Vertical, LB & FI Wing को भेजेगी।\n"
                "3. Maker और Checker अनुमोदन के बाद ID अनब्लॉक होकर SMS आ जाएगा।"
            ),
        },
    },
    {
        "id": 50,
        "category": "sop_guides",
        "codes": ["INSTANT_AC", "AOF_RETRY"],
        "display_code": "INSTANT A/C",
        "title": "Instant Account Opening & Timeout Retry (AOF)",
        "error_en": "User Manual: Instant SB Account Opening & Retry Account Opening after Timeout",
        "keywords": [
            "instant account opening", "sb account opening", "retry account opening",
            "aof number", "form 60", "form60", "census village", "lgd district",
            "re-submit account", "account opening timeout",
        ],
        "solution": {
            "en": (
                "1. Open Enrollment > Account Opening, enter UID/VID, mobile, optional email, select consent language, and tap Do eKYC (biometric or face).\n"
                "2. Select LGD & Census District/Sub-District/Village, enter father's name and PAN (or Form 60), then validate mobile/email OTP.\n"
                "3. Enter personal, income, AePS (Y/N), and Nominee/Guardian details and click Submit.\n"
                "If timeout occurs: Open 'Retry SB Account Opening', enter the AOF number, check failure reason, give consent, and click RE-SUBMIT."
            ),
            "ta": (
                "1. Enrollment > Account Opening சென்று UID/VID, மொபைல், consent தேர்வு செய்து Do eKYC செய்யவும்.\n"
                "2. LGD & Census விவரங்கள், தந்தை பெயர் மற்றும் PAN (அல்லது Form 60) உள்ளிட்டு OTP சரிபார்க்கவும்.\n"
                "3. வருமானம், AePS, மற்றும் Nominee விவரங்களை நிரப்பி Submit கிளிக் செய்யவும்.\n"
                "Timeout ஆனால்: 'Retry SB Account Opening' சென்று AOF எண் உள்ளிட்டு RE-SUBMIT கிளிக் செய்யவும்."
            ),
            "te": (
                "1. Enrollment > Account Opening తెరిచి UID/VID, మొబైల్, consent ఎంచుకుని Do eKYC చేయండి.\n"
                "2. LGD & Census వివరాలు, తండ్రి పేరు, PAN (లేదా Form 60) ఇచ్చి OTP ధృవీకరించండి.\n"
                "3. ఆదాయం, AePS, Nominee వివరాలు నింపి Submit నొక్కండి.\n"
                "Timeout అయితే: 'Retry SB Account Opening' లో AOF నంబర్ ఎంటర్ చేసి RE-SUBMIT క్లిక్ చేయండి."
            ),
            "hi": (
                "1. Enrollment > Account Opening में UID/VID, मोबाइल, consent चुनें और Do eKYC करें।\n"
                "2. LGD व Census विवरण, पिता का नाम और PAN (या Form 60) भरकर OTP वेरिफाई करें।\n"
                "3. आय, AePS व Nominee विवरण भरकर Submit दबाएँ।\n"
                "Timeout होने पर: 'Retry SB Account Opening' में AOF नंबर डालकर RE-SUBMIT दबाएँ।"
            ),
        },
    },
    {
        "id": 51,
        "category": "sop_guides",
        "codes": ["DEBIT_CARD", "RUPAY_FLAG"],
        "display_code": "DEBIT CARD",
        "title": "RuPay Debit Card Flagging During Account Opening",
        "error_en": "User Manual: Enabling RuPay Debit Card Flagging While Initiating Account in BC Channel",
        "keywords": [
            "apply debit card", "rupay debit card", "debit card flagging",
            "personalized card", "non-personalized card", "form 97", "30 days activate",
            "debit card manual", "account opening debit card",
        ],
        "solution": {
            "en": (
                "1. Go to Enrollment > Account Opening, complete Aadhaar eKYC, verify details, select Census/LGD and PAN / Form 97, and validate mobile OTP.\n"
                "2. Enter personal details, then select Debit Card facility and choose card type:\n"
                "   • Personalized card: Delivered to customer's address once the account is activated.\n"
                "   • Non-personalized card: Customer must request at the branch during activation.\n"
                "3. Complete nominee details and submit to print the account slip.\n"
                "Important: If the account is not activated within 30 days, the card will not be sent automatically and must be requested at the branch."
            ),
            "ta": (
                "1. Enrollment > Account Opening சென்று eKYC, Census/LGD, PAN / Form 97 மற்றும் OTP சரிபார்க்கவும்.\n"
                "2. Personal details பின் Debit Card வகை தேர்வு செய்யவும்: Personalized (கணக்கு activated ஆன பின் முகவரிக்கு வரும்) அல்லது Non-personalized (கிளையில் கேட்க வேண்டும்).\n"
                "3. Nominee விவரங்களை நிரப்பி Submit செய்து print slip வழங்கவும்.\n"
                "முக்கியம்: 30 நாட்களுக்குள் கணக்கு activate ஆகவில்லை என்றால் கார்டு தானாக வராது; கிளையில் கேட்க வேண்டும்."
            ),
            "te": (
                "1. Enrollment > Account Opening లో eKYC, Census/LGD, PAN / Form 97 మరియు OTP ధృవీకరించండి.\n"
                "2. Personal details తర్వాత Debit Card రకం ఎంచుకోండి: Personalized (ఖాతా యాక్టివేట్ అయ్యాక చిరునామాకు వస్తుంది) లేదా Non-personalized (బ్రాంచ్‌లో అడగాలి).\n"
                "3. Nominee వివరాలు నింపి Submit చేసి ప్రింట్ స్లిప్ ఇవ్వండి.\n"
                "ముఖ్యం: 30 రోజుల్లో ఖాతా యాక్టివేట్ కాకపోతే కార్డ్ రాదు; బ్రాంచ్‌లో అభ్యర్థించాలి."
            ),
            "hi": (
                "1. Enrollment > Account Opening में eKYC, Census/LGD, PAN / Form 97 और OTP सत्यापित करें।\n"
                "2. Personal details के बाद Debit Card प्रकार चुनें: Personalized (खाता सक्रिय होने पर पते पर आएगा) या Non-personalized (ब्रांच में माँगना होगा)।\n"
                "3. Nominee विवरण भरकर Submit करें और प्रिंट स्लिप दें।\n"
                "महत्वपूर्ण: अगर 30 दिन में खाता सक्रिय नहीं हुआ, तो कार्ड स्वतः नहीं मिलेगा और ब्रांच में आवेदन करना होगा।"
            ),
        },
    },
    {
        "id": 52,
        "category": "sop_guides",
        "codes": ["PMJDY_RUPAY", "BCS565"],
        "display_code": "PMJDY CARD",
        "title": "PMJDY RuPay Card Flagging Circular (5-Day CDD Rule)",
        "error_en": "Ref: HOBLR:LB&FI: BCS:565:2026-27 (Date: 12.11.2026) — PMJDY RuPay Card Flagging",
        "keywords": [
            "pmjdy", "pmjdy rupay", "bcs:565", "565", "cdd", "5 days",
            "customer due diligence 5 days", "hobcs@canarabank.com", "080-22356195",
        ],
        "solution": {
            "en": (
                "Per Canara Bank Circular Ref: HOBLR:LB&FI: BCS:565:2026-27 (dated 12.11.2026):\n"
                "1. Actively use the PMJDY RuPay Card Flagging option while opening every new PMJDY account so cards are issued without delay.\n"
                "2. Advise every customer to complete Customer Due Diligence (CDD) within 5 days of account opening.\n"
                "Contact (LB & FI Wing, HO Annexe Bengaluru): hobcs@canarabank.com | Tel: 080-22356195."
            ),
            "ta": (
                "Canara Bank சுற்றறிக்கை (BCS:565:2026-27, தேதி 12.11.2026):\n"
                "1. புதிய PMJDY கணக்கு திறக்கும்போது PMJDY RuPay Card Flagging விருப்பத்தைத் தவறாமல் பயன்படுத்தவும்.\n"
                "2. கணக்கு திறந்த 5 நாட்களுக்குள் Customer Due Diligence (CDD) முடிக்க வாடிக்கையாளருக்கு அறிவுறுத்தவும்.\n"
                "தொடர்பு: hobcs@canarabank.com | 080-22356195."
            ),
            "te": (
                "Canara Bank సర్క్యులర్ (BCS:565:2026-27, తేదీ 12.11.2026):\n"
                "1. కొత్త PMJDY ఖాతా తెరిచేటప్పుడు PMJDY RuPay Card Flagging ఆప్షన్‌ను తప్పకుండా ఉపయోగించండి.\n"
                "2. ఖాతా తెరిచిన 5 రోజులలోపు Customer Due Diligence (CDD) పూర్తి చేయమని కస్టమర్‌కు సూచించండి.\n"
                "సంప్రదించండి: hobcs@canarabank.com | 080-22356195."
            ),
            "hi": (
                "Canara Bank परिपत्र (BCS:565:2026-27, दिनांक 12.11.2026):\n"
                "1. नया PMJDY खाता खोलते समय PMJDY RuPay Card Flagging विकल्प का अवश्य उपयोग करें ताकि कार्ड बिना देरी जारी हों।\n"
                "2. ग्राहक को खाता खुलने के 5 दिनों के भीतर Customer Due Diligence (CDD) पूरा करने की सलाह दें।\n"
                "संपर्क: hobcs@canarabank.com | 080-22356195।"
            ),
        },
    },
    {
        "id": 53,
        "category": "sop_guides",
        "codes": ["EMM_SUPPORT"],
        "display_code": "EMM CONTACT",
        "title": "Official EMM / MaaS360 Support Contact",
        "error_en": "EMM Support Contact — MaaS360 Related Issues",
        "keywords": [
            "emm support", "emmsupport@canarabank.com", "maas360 support",
            "support email", "contact emm", "who to contact for maas360",
            "சப்போர்ட் மெயில்", "సపోర్ట్ మెయిల్", "सपोर्ट ईमेल",
        ],
        "solution": {
            "en": (
                "For any MaaS360 / MDM / Kiosk / enrollment issues, email: emmsupport@canarabank.com\n"
                "Include these 4 details:\n"
                "1. TID\n2. Issue Description\n3. Error screenshot (or My Device page screenshot)\n4. Device Serial Number / IMEI (if required)\n"
                "Note: EMM does not handle hardware issues or inside-app banking errors."
            ),
            "ta": (
                "MaaS360 / MDM / Kiosk / enrollment பிரச்சனைகளுக்கு மின்னஞ்சல்: emmsupport@canarabank.com\n"
                "அனுப்ப வேண்டியவை: TID, பிரச்சனை விளக்கம், screenshot (அல்லது My Device screenshot), மற்றும் Serial Number / IMEI."
            ),
            "te": (
                "MaaS360 / MDM / Kiosk / enrollment సమస్యలకు ఈమెయిల్: emmsupport@canarabank.com\n"
                "పంపాల్సిన వివరాలు: TID, సమస్య వివరణ, స్క్రీన్‌షాట్ (లేదా My Device స్క్రీన్‌షాట్), మరియు Serial Number / IMEI."
            ),
            "hi": (
                "MaaS360 / MDM / Kiosk / enrollment समस्या के लिए ईमेल करें: emmsupport@canarabank.com\n"
                "शामिल करें: TID, समस्या का विवरण, स्क्रीनशॉट (या My Device पेज), और Device Serial Number / IMEI।"
            ),
        },
    },
    {
        "id": 54,
        "category": "sop_guides",
        "codes": ["BC_SERVICES", "BEST_PRACTICES"],
        "display_code": "FI V1.3 GUIDE",
        "title": "FI Services V1.3 — Best Practices, 2FA Login & Menus",
        "error_en": "SOP - FI Services V1.3 & Updated BC App UI Channel Guide",
        "keywords": [
            "bc services", "best practices", "2fa login", "20 minutes timeout",
            "face auth", "new ui", "menu list", "bbps", "udir", "pmjjby",
            "pmsby", "apy", "nps", "ppf", "ssy", "jeevan praman", "shg dual auth", "bfd",
        ],
        "solution": {
            "en": (
                "Key Best Practices (FI Services V1.3):\n"
                "• Android 13+, GPS enabled, approved L1 RD scanner & printer, strong network.\n"
                "• Operate within 20 km of base location and outside 100 m of linked branch. App times out after 20 min inactivity.\n"
                "• Daily 2FA login: 1st login uses OTP + Biometric/Face; later logins same day use OTP. Use Face Auth in good lighting against a plain background if scanner fails.\n"
                "• Never factory reset after MDM enrollment. Do not interchange TABs between agents (causes DB126).\n"
                "4 Main Menus: Transactions (AePS, RuPay, SHG Dual Auth, TPD, NEFT/IMPS, BBPS, UDIR), Enrollments (SB/RD/TD, PMJJBY, PMSBY, APY, NPS, PPF, SSY, Jeevan Praman), Customer Additional Services, and BC Agent Services."
            ),
            "ta": (
                "முக்கிய வழிமுறைகள் (FI Services V1.3):\n"
                "• Android 13+, GPS ON, L1 RD scanner, நிலையான இணையம். Base-லிருந்து 20 km உள்ளேயும், கிளையிலிருந்து 100 m வெளியேயும் செயல்படவும்.\n"
                "• 20 நிமிட செயலற்ற நிலைக்குப் பிறகு app timeout ஆகும். தினசரி முதல் லாகின்: OTP + Biometric/Face.\n"
                "• MDM செய்த பிறகு factory reset செய்ய வேண்டாம்; TAB-ஐ மற்ற ஏஜென்ட்களுடன் மாற்ற வேண்டாம்.\n"
                "4 மெனுக்கள்: Transactions, Enrollments, Customer Additional Services, BC Agent Services."
            ),
            "te": (
                "ముఖ్య నియమాలు (FI Services V1.3):\n"
                "• Android 13+, GPS ON, L1 RD scanner, స్థిరమైన ఇంటర్నెట్. బేస్ నుండి 20 km లోపు, బ్రాంచ్ నుండి 100 m బయట పనిచేయాలి.\n"
                "• 20 నిమిషాల తర్వాత యాప్ timeout అవుతుంది. రోజులో మొదటి లాగిన్: OTP + Biometric/Face.\n"
                "• MDM తర్వాత factory reset చేయవద్దు; TAB ను వేరే ఏజెంట్లకు ఇవ్వవద్దు.\n"
                "4 మెనూలు: Transactions, Enrollments, Customer Additional Services, BC Agent Services."
            ),
            "hi": (
                "मुख्य दिशानिर्देश (FI Services V1.3):\n"
                "• Android 13+, GPS ON, L1 RD स्कैनर, मजबूत नेटवर्क। बेस लोकेशन से 20 km के भीतर और ब्रांच से 100 m बाहर कार्य करें।\n"
                "• 20 मिनट निष्क्रियता पर ऐप timeout होगा। दिन का पहला लॉगिन: OTP + Biometric/Face।\n"
                "• MDM के बाद factory reset न करें और TAB दूसरे एजेंट से न बदलें।\n"
                "4 मुख्य मेनू: Transactions, Enrollments, Customer Additional Services, BC Agent Services।"
            ),
        },
    },
]
