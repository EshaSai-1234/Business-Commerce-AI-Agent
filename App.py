import re
import streamlit as st
import pandas as pd
from rapidfuzz import process, fuzz
from streamlit_javascript import st_javascript

st.set_page_config(page_title="Business Commerce AI Agent", page_icon="🇮🇳", layout="wide")

LANGS = ["English", "Hindi", "Telugu", "Tamil", "Kannada"]
LANG_CODES = {"English": "en-IN", "Hindi": "hi-IN", "Telugu": "te-IN", "Tamil": "ta-IN", "Kannada": "kn-IN"}
AGENT_KEYS = ["dashboard", "product", "pricing", "inventory", "marketing", "finance", "support", "general", "schemes"]

if "chat_history" not in st.session_state:
    st.session_state.chat_history = {}
if "scheme_chat_history" not in st.session_state:
    st.session_state.scheme_chat_history = {}
if "speech_text" not in st.session_state:
    st.session_state.speech_text = ""

UI = {
    "English": {
        "title": "Business Commerce AI Agent",
        "subtitle": "An Autonomous Multi-Agent AI Co-founder for Business",
        "language": "🌐 Language", "choose_agent": "Choose Agent",
        "agent_dashboard": "Dashboard", "agent_product": "Product Agent", "agent_pricing": "Pricing Agent",
        "agent_inventory": "Inventory Agent", "agent_marketing": "Marketing Agent", "agent_finance": "Finance Agent",
        "agent_support": "Customer Support Agent", "agent_general": "General AI Assistant",
        "agent_schemes": "Government Schemes Agent",
        "dash_header": "📊 Seller Dashboard", "products": "Products", "revenue": "Revenue", "profit": "Profit",
        "orders": "Orders", "upload_csv": "Upload Sales CSV", "upload_label": "Upload CSV",
        "product_header": "🛍 Product Agent", "product_name": "Product Name", "category": "Category",
        "generate_product": "Generate Product", "product_generated": "Product Generated",
        "pricing_header": "💰 Pricing Agent", "cost": "Cost", "shipping": "Shipping", "profit_pct": "Profit %",
        "calculate": "Calculate", "price_result": "Price: ₹{price:.2f}",
        "inventory_header": "📦 Inventory Agent", "stock": "Stock", "daily_sales": "Daily Sales",
        "forecast": "Forecast", "days_left": "Days Left",
        "marketing_header": "📢 Marketing Agent", "product": "Product", "festival": "Festival",
        "generate_campaign": "Generate Campaign", "campaign": "Campaign",
        "finance_header": "💵 Finance Agent", "expense": "Expense", "analyze": "Analyze", "margin": "Margin",
        "support_header": "💬 Customer Support Agent", "customer_name": "Customer Name", "order_id": "Order ID",
        "customer_query": "Customer Query", "customer_mood": "Customer Mood", "respond": "Respond",
        "general_header": "🤖 General AI Assistant", "ask_anything": "Ask anything", "get_answer": "Get Answer",
        "chat_history": "Chat History", "you": "You", "ai": "AI",
        "speak": "🎤 Speak", "listening": "Listening...", "speech_unsupported": "Speech not supported in this browser",
        "cat_fashion": "Fashion", "cat_electronics": "Electronics", "cat_home": "Home", "cat_beauty": "Beauty", "cat_grocery": "Grocery",
        "fest_normal": "Normal", "fest_diwali": "Diwali", "fest_sankranti": "Sankranti", "fest_christmas": "Christmas", "fest_eid": "Eid",
        "mood_normal": "Normal", "mood_angry": "Angry", "mood_urgent": "Urgent",
        "product_desc": "High-quality {product} for Indian customers.\n\nCategory: {category}",
        "campaign_tpl": "🔥 {festival} Offer\n\nBuy {product} today.\n\nLimited Stock.\n\nShop Now!",
        "premium": "Premium {product}", "tags": "#trending #meesho",
        "greeting": "Hello 👋\n\nI can answer about:\n• Business\n• Finance\n• Marketing\n• AI\n• Technology\n• GST\n• Startup",
        "fallback": "Sorry.\n\nTry asking about:\n• Profit\n• Revenue\n• Marketing\n• GST\n• Startup\n• Business\n• AI",
        "schemes_header": "🏛 Government Schemes Agent",
        "schemes_ask": "Ask about government schemes for business",
        "schemes_greeting": "Hello 👋\n\nI can help with:\n• Mudra Loan\n• PMEGP\n• Stand-Up India\n• Udyam / MSME Registration\n• Startup India\n• CGTMSE\n• MSME Samadhaan\n• Export benefits",
        "schemes_fallback": "Sorry, I don't have that scheme.\n\nTry asking about:\n• Mudra\n• PMEGP\n• Stand-Up India\n• Udyam\n• Startup India\n• CGTMSE\n• MSME Samadhaan\n• Export subsidy",
    },
    "Hindi": {
        "title": "बिज़नेस कॉमर्स AI एजेंट", "subtitle": "व्यवसाय के लिए स्वायत्त मल्टी-एजेंट AI सह-संस्थापक",
        "language": "🌐 भाषा", "choose_agent": "एजेंट चुनें",
        "agent_dashboard": "डैशबोर्ड", "agent_product": "उत्पाद एजेंट", "agent_pricing": "मूल्य एजेंट",
        "agent_inventory": "इन्वेंटरी एजेंट", "agent_marketing": "मार्केटिंग एजेंट", "agent_finance": "वित्त एजेंट",
        "agent_support": "ग्राहक सहायता एजेंट", "agent_general": "सामान्य AI सहायक",
        "agent_schemes": "सरकारी योजनाएं एजेंट",
        "dash_header": "📊 विक्रेता डैशबोर्ड", "products": "उत्पाद", "revenue": "आय", "profit": "लाभ",
        "orders": "ऑर्डर", "upload_csv": "बिक्री CSV अपलोड करें", "upload_label": "CSV अपलोड करें",
        "product_header": "🛍 उत्पाद एजेंट", "product_name": "उत्पाद का नाम", "category": "श्रेणी",
        "generate_product": "उत्पाद बनाएं", "product_generated": "उत्पाद तैयार",
        "pricing_header": "💰 मूल्य एजेंट", "cost": "लागत", "shipping": "शिपिंग", "profit_pct": "लाभ %",
        "calculate": "गणना करें", "price_result": "मूल्य: ₹{price:.2f}",
        "inventory_header": "📦 इन्वेंटरी एजेंट", "stock": "स्टॉक", "daily_sales": "दैनिक बिक्री",
        "forecast": "पूर्वानुमान", "days_left": "शेष दिन",
        "marketing_header": "📢 मार्केटिंग एजेंट", "product": "उत्पाद", "festival": "त्योहार",
        "generate_campaign": "अभियान बनाएं", "campaign": "अभियान",
        "finance_header": "💵 वित्त एजेंट", "expense": "खर्च", "analyze": "विश्लेषण", "margin": "मार्जिन",
        "support_header": "💬 ग्राहक सहायता एजेंट", "customer_name": "ग्राहक का नाम", "order_id": "ऑर्डर ID",
        "customer_query": "ग्राहक प्रश्न", "customer_mood": "ग्राहक मूड", "respond": "उत्तर दें",
        "general_header": "🤖 सामान्य AI सहायक", "ask_anything": "कुछ भी पूछें", "get_answer": "उत्तर पाएं",
        "chat_history": "चैट इतिहास", "you": "आप", "ai": "AI",
        "speak": "🎤 बोलें", "listening": "सुन रहा है...", "speech_unsupported": "यह ब्राउज़र स्पीच सपोर्ट नहीं करता",
        "cat_fashion": "फैशन", "cat_electronics": "इलेक्ट्रॉनिक्स", "cat_home": "घर", "cat_beauty": "सौंदर्य", "cat_grocery": "किराना",
        "fest_normal": "सामान्य", "fest_diwali": "दिवाली", "fest_sankranti": "संक्रांति", "fest_christmas": "क्रिसमस", "fest_eid": "ईद",
        "mood_normal": "सामान्य", "mood_angry": "नाराज", "mood_urgent": "तत्काल",
        "product_desc": "भारतीय ग्राहकों के लिए उच्च गुणवत्ता {product}।\n\nश्रेणी: {category}",
        "campaign_tpl": "🔥 {festival} ऑफर\n\nआज {product} खरीदें।\n\nसीमित स्टॉक।\n\nअभी खरीदें!",
        "premium": "प्रीमियम {product}", "tags": "#trending #meesho",
        "greeting": "नमस्ते 👋\n\nमैं इन विषयों पर उत्तर दे सकता हूँ:\n• व्यापार\n• वित्त\n• मार्केटिंग\n• AI\n• तकनीक\n• GST\n• स्टार्टअप",
        "fallback": "क्षमा करें।\n\nइन विषयों के बारे में पूछें:\n• लाभ\n• आय\n• मार्केटिंग\n• GST\n• स्टार्टअप\n• व्यापार\n• AI",
        "schemes_header": "🏛 सरकारी योजनाएं एजेंट",
        "schemes_ask": "व्यवसाय के लिए सरकारी योजनाओं के बारे में पूछें",
        "schemes_greeting": "नमस्ते 👋\n\nमैं इन योजनाओं में मदद कर सकता हूँ:\n• मुद्रा ऋण\n• PMEGP\n• स्टैंड-अप इंडिया\n• उद्यम / MSME पंजीकरण\n• स्टार्टअप इंडिया\n• CGTMSE\n• MSME समाधान\n• निर्यात लाभ",
        "schemes_fallback": "क्षमा करें, यह योजना उपलब्ध नहीं है।\n\nइनके बारे में पूछें:\n• मुद्रा\n• PMEGP\n• स्टैंड-अप इंडिया\n• उद्यम\n• स्टार्टअप इंडिया\n• CGTMSE\n• MSME समाधान",
    },
    "Telugu": {
        "title": "బిజినెస్ కామర్స్ AI ఏజెంట్", "subtitle": "వ్యాపారానికి స్వయంచాలక మల్టీ-ఏజెంట్ AI సహ-స్థాపకుడు",
        "language": "🌐 భాష", "choose_agent": "ఏజెంట్ ఎంచుకోండి",
        "agent_dashboard": "డాష్‌బోర్డ్", "agent_product": "ఉత్పత్తి ఏజెంట్", "agent_pricing": "ధర ఏజెంట్",
        "agent_inventory": "ఇన్వెంటరీ ఏజెంట్", "agent_marketing": "మార్కెటింగ్ ఏజెంట్", "agent_finance": "ఫైనాన్స్ ఏజెంట్",
        "agent_support": "కస్టమర్ సపోర్ట్ ఏజెంట్", "agent_general": "జనరల్ AI అసిస్టెంట్",
        "agent_schemes": "ప్రభుత్వ పథకాల ఏజెంట్",
        "dash_header": "📊 సెల్లర్ డాష్‌బోర్డ్", "products": "ఉత్పత్తులు", "revenue": "ఆదాయం", "profit": "లాభం",
        "orders": "ఆర్డర్లు", "upload_csv": "సేల్స్ CSV అప్‌లోడ్", "upload_label": "CSV అప్‌లోడ్",
        "product_header": "🛍 ఉత్పత్తి ఏజెంట్", "product_name": "ఉత్పత్తి పేరు", "category": "వర్గం",
        "generate_product": "ఉత్పత్తి సృష్టించు", "product_generated": "ఉత్పత్తి సిద్ధం",
        "pricing_header": "💰 ధర ఏజెంట్", "cost": "ఖర్చు", "shipping": "షిప్పింగ్", "profit_pct": "లాభ %",
        "calculate": "లెక్కించు", "price_result": "ధర: ₹{price:.2f}",
        "inventory_header": "📦 ఇన్వెంటరీ ఏజెంట్", "stock": "స్టాక్", "daily_sales": "రోజువారీ అమ్మకాలు",
        "forecast": "అంచనా", "days_left": "మిగిలిన రోజులు",
        "marketing_header": "📢 మార్కెటింగ్ ఏజెంట్", "product": "ఉత్పత్తి", "festival": "పండుగ",
        "generate_campaign": "ప్రచారం సృష్టించు", "campaign": "ప్రచారం",
        "finance_header": "💵 ఫైనాన్స్ ఏజెంట్", "expense": "ఖర్చు", "analyze": "విశ్లేషించు", "margin": "మార్జిన్",
        "support_header": "💬 కస్టమర్ సపోర్ట్ ఏజెంట్", "customer_name": "కస్టమర్ పేరు", "order_id": "ఆర్డర్ ID",
        "customer_query": "కస్టమర్ ప్రశ్న", "customer_mood": "కస్టమర్ మూడ్", "respond": "సమాధానం",
        "general_header": "🤖 జనరల్ AI అసిస్టెంట్", "ask_anything": "ఏదైనా అడగండి", "get_answer": "సమాధానం పొందండి",
        "chat_history": "చాట్ చరిత్ర", "you": "మీరు", "ai": "AI",
        "speak": "🎤 మాట్లాడండి", "listening": "వింటోంది...", "speech_unsupported": "ఈ బ్రౌజర్ స్పీచ్‌కు మద్దతు లేదు",
        "cat_fashion": "ఫ్యాషన్", "cat_electronics": "ఎలక్ట్రానిక్స్", "cat_home": "హోమ్", "cat_beauty": "బ్యూటీ", "cat_grocery": "కిరాణా",
        "fest_normal": "సాధారణ", "fest_diwali": "దీపావళి", "fest_sankranti": "సంక్రాంతి", "fest_christmas": "క్రిస్మస్", "fest_eid": "ఈద్",
        "mood_normal": "సాధారణ", "mood_angry": "కోపం", "mood_urgent": "అత్యవసరం",
        "product_desc": "భారతీయ కస్టమర్ల కోసం అధిక నాణ్యత {product}.\n\nవర్గం: {category}",
        "campaign_tpl": "🔥 {festival} ఆఫర్\n\nఈరోజే {product} కొనండి.\n\nపరిమిత స్టాక్.\n\nఇప్పుడే కొనండి!",
        "premium": "ప్రీమియం {product}", "tags": "#trending #meesho",
        "greeting": "నమస్కారం 👋\n\nనేను ఇవి చెప్పగలను:\n• వ్యాపారం\n• ఫైనాన్స్\n• మార్కెటింగ్\n• AI\n• టెక్నాలజీ\n• GST\n• స్టార్టప్",
        "fallback": "క్షమించండి.\n\nఇవి అడగండి:\n• లాభం\n• ఆదాయం\n• మార్కెటింగ్\n• GST\n• స్టార్టప్\n• వ్యాపారం\n• AI",
        "schemes_header": "🏛 ప్రభుత్వ పథకాల ఏజెంట్",
        "schemes_ask": "వ్యాపారానికి ప్రభుత్వ పథకాల గురించి అడగండి",
        "schemes_greeting": "నమస్కారం 👋\n\nనేను ఇవి చెప్పగలను:\n• ముద్రా రుణం\n• PMEGP\n• స్టాండ్-అప్ ఇండియా\n• ఉద్యమ్ / MSME నమోదు\n• స్టార్టప్ ఇండియా\n• CGTMSE\n• MSME సమాధాన్\n• ఎగుమతి ప్రయోజనాలు",
        "schemes_fallback": "క్షమించండి, ఈ పథకం లేదు.\n\nఇవి అడగండి:\n• ముద్రా\n• PMEGP\n• స్టాండ్-అప్ ఇండియా\n• ఉద్యమ్\n• స్టార్టప్ ఇండియా\n• CGTMSE",
    },
    "Tamil": {
        "title": "பிசினஸ் காமர்ஸ் AI முகவர்", "subtitle": "வணிகத்திற்கான தன்னாட்சி பல-முகவர் AI இணை நிறுவனர்",
        "language": "🌐 மொழி", "choose_agent": "முகவரைத் தேர்ந்தெடுக்கவும்",
        "agent_dashboard": "டாஷ்போர்டு", "agent_product": "தயாரிப்பு முகவர்", "agent_pricing": "விலை முகவர்",
        "agent_inventory": "சரக்கு முகவர்", "agent_marketing": "சந்தைப்படுத்தல் முகவர்", "agent_finance": "நிதி முகவர்",
        "agent_support": "வாடிக்கையாளர் ஆதரவு முகவர்", "agent_general": "பொது AI உதவியாளர்",
        "agent_schemes": "அரசு திட்டங்கள் முகவர்",
        "dash_header": "📊 விற்பனையாளர் டாஷ்போர்டு", "products": "தயாரிப்புகள்", "revenue": "வருவாய்", "profit": "லாபம்",
        "orders": "ஆர்டர்கள்", "upload_csv": "விற்பனை CSV பதிவேற்றம்", "upload_label": "CSV பதிவேற்றம்",
        "product_header": "🛍 தயாரிப்பு முகவர்", "product_name": "தயாரிப்பு பெயர்", "category": "வகை",
        "generate_product": "தயாரிப்பு உருவாக்கு", "product_generated": "தயாரிப்பு தயார்",
        "pricing_header": "💰 விலை முகவர்", "cost": "செலவு", "shipping": "ஷிப்பிங்", "profit_pct": "லாப %",
        "calculate": "கணக்கிடு", "price_result": "விலை: ₹{price:.2f}",
        "inventory_header": "📦 சரக்கு முகவர்", "stock": "பங்கு", "daily_sales": "தினசரி விற்பனை",
        "forecast": "முன்னறிவிப்பு", "days_left": "மீதமுள்ள நாட்கள்",
        "marketing_header": "📢 சந்தைப்படுத்தல் முகவர்", "product": "தயாரிப்பு", "festival": "திருவிழா",
        "generate_campaign": "பிரச்சாரம் உருவாக்கு", "campaign": "பிரச்சாரம்",
        "finance_header": "💵 நிதி முகவர்", "expense": "செலவு", "analyze": "பகுப்பாய்வு", "margin": "விளிம்பு",
        "support_header": "💬 வாடிக்கையாளர் ஆதரவு முகவர்", "customer_name": "வாடிக்கையாளர் பெயர்", "order_id": "ஆர்டர் ID",
        "customer_query": "வாடிக்கையாளர் கேள்வி", "customer_mood": "வாடிக்கையாளர் மனநிலை", "respond": "பதிலளி",
        "general_header": "🤖 பொது AI உதவியாளர்", "ask_anything": "எதையும் கேளுங்கள்", "get_answer": "பதில் பெறு",
        "chat_history": "அரட்டை வரலாறு", "you": "நீங்கள்", "ai": "AI",
        "speak": "🎤 பேசுங்கள்", "listening": "கேட்கிறது...", "speech_unsupported": "இந்த உலாவி பேச்சை ஆதரிக்காது",
        "cat_fashion": "ஃபேஷன்", "cat_electronics": "மின்னணு", "cat_home": "வீடு", "cat_beauty": "அழகு", "cat_grocery": "மளிகை",
        "fest_normal": "சாதாரண", "fest_diwali": "தீபாவளி", "fest_sankranti": "பொங்கல்", "fest_christmas": "கிறிஸ்துமஸ்", "fest_eid": "ஈத்",
        "mood_normal": "சாதாரண", "mood_angry": "கோபம்", "mood_urgent": "அவசரம்",
        "product_desc": "இந்திய வாடிக்கையாளர்களுக்கு உயர்தர {product}.\n\nவகை: {category}",
        "campaign_tpl": "🔥 {festival} சலுகை\n\nஇன்று {product} வாங்குங்கள்.\n\nவரையறுக்கப்பட்ட பங்கு.\n\nஇப்போது வாங்குங்கள்!",
        "premium": "பிரீமியம் {product}", "tags": "#trending #meesho",
        "greeting": "வணக்கம் 👋\n\nஇவற்றை பதிலளிக்க முடியும்:\n• வணிகம்\n• நிதி\n• சந்தைப்படுத்தல்\n• AI\n• தொழில்நுட்பம்\n• GST\n• ஸ்டார்ட்அப்",
        "fallback": "மன்னிக்கவும்.\n\nஇவற்றை கேளுங்கள்:\n• லாபம்\n• வருவாய்\n• சந்தைப்படுத்தல்\n• GST\n• ஸ்டார்ட்அப்\n• வணிகம்\n• AI",
        "schemes_header": "🏛 அரசு திட்டங்கள் முகவர்",
        "schemes_ask": "வணிகத்திற்கான அரசு திட்டங்கள் பற்றி கேளுங்கள்",
        "schemes_greeting": "வணக்கம் 👋\n\nஇவற்றில் உதவ முடியும்:\n• முத்ரா கடன்\n• PMEGP\n• ஸ்டாண்ட்-அப் இந்தியா\n• உத்யம் / MSME பதிவு\n• ஸ்டார்ட்அப் இந்தியா\n• CGTMSE\n• MSME சமாதான்\n• ஏற்றுமதி சலுகைகள்",
        "schemes_fallback": "மன்னிக்கவும், இந்த திட்டம் இல்லை.\n\nஇவற்றை கேளுங்கள்:\n• முத்ரா\n• PMEGP\n• ஸ்டாண்ட்-அப் இந்தியா\n• உத்யம்\n• ஸ்டார்ட்அப் இந்தியா",
    },
    "Kannada": {
        "title": "ಬಿಸಿನೆಸ್ ಕಾಮರ್ಸ್ AI ಏಜೆಂಟ್", "subtitle": "ವ್ಯಾಪಾರಕ್ಕಾಗಿ ಸ್ವಾಯತ್ತ ಮಲ್ಟಿ-ಏಜೆಂಟ್ AI ಸಹ-ಸ್ಥಾಪಕ",
        "language": "🌐 ಭಾಷೆ", "choose_agent": "ಏಜೆಂಟ್ ಆಯ್ಕೆಮಾಡಿ",
        "agent_dashboard": "ಡ್ಯಾಶ್‌ಬೋರ್ಡ್", "agent_product": "ಉತ್ಪನ್ನ ಏಜೆಂಟ್", "agent_pricing": "ಬೆಲೆ ಏಜೆಂಟ್",
        "agent_inventory": "ಇನ್ವೆಂಟರಿ ಏಜೆಂಟ್", "agent_marketing": "ಮಾರ್ಕೆಟಿಂಗ್ ಏಜೆಂಟ್", "agent_finance": "ಹಣಕಾಸು ಏಜೆಂಟ್",
        "agent_support": "ಗ್ರಾಹಕ ಬೆಂಬಲ ಏಜೆಂಟ್", "agent_general": "ಸಾಮಾನ್ಯ AI ಸಹಾಯಕ",
        "agent_schemes": "ಸರ್ಕಾರಿ ಯೋಜನೆಗಳ ಏಜೆಂಟ್",
        "dash_header": "📊 ಮಾರಾಟಗಾರ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್", "products": "ಉತ್ಪನ್ನಗಳು", "revenue": "ಆದಾಯ", "profit": "ಲಾಭ",
        "orders": "ಆರ್ಡರ್‌ಗಳು", "upload_csv": "ಮಾರಾಟ CSV ಅಪ್‌ಲೋಡ್", "upload_label": "CSV ಅಪ್‌ಲೋಡ್",
        "product_header": "🛍 ಉತ್ಪನ್ನ ಏಜೆಂಟ್", "product_name": "ಉತ್ಪನ್ನದ ಹೆಸರು", "category": "ವರ್ಗ",
        "generate_product": "ಉತ್ಪನ್ನ ರಚಿಸಿ", "product_generated": "ಉತ್ಪನ್ನ ಸಿದ್ಧ",
        "pricing_header": "💰 ಬೆಲೆ ಏಜೆಂಟ್", "cost": "ಖರ್ಚು", "shipping": "ಶಿಪ್ಪಿಂಗ್", "profit_pct": "ಲಾಭ %",
        "calculate": "ಲೆಕ್ಕ ಹಾಕಿ", "price_result": "ಬೆಲೆ: ₹{price:.2f}",
        "inventory_header": "📦 ಇನ್ವೆಂಟರಿ ಏಜೆಂಟ್", "stock": "ಸ್ಟಾಕ್", "daily_sales": "ದೈನಂದಿನ ಮಾರಾಟ",
        "forecast": "ಅಂದಾಜು", "days_left": "ಉಳಿದ ದಿನಗಳು",
        "marketing_header": "📢 ಮಾರ್ಕೆಟಿಂಗ್ ಏಜೆಂಟ್", "product": "ಉತ್ಪನ್ನ", "festival": "ಹಬ್ಬ",
        "generate_campaign": "ಪ್ರಚಾರ ರಚಿಸಿ", "campaign": "ಪ್ರಚಾರ",
        "finance_header": "💵 ಹಣಕಾಸು ಏಜೆಂಟ್", "expense": "ಖರ್ಚು", "analyze": "ವಿಶ್ಲೇಷಿಸಿ", "margin": "ಮಾರ್ಜಿನ್",
        "support_header": "💬 ಗ್ರಾಹಕ ಬೆಂಬಲ ಏಜೆಂಟ್", "customer_name": "ಗ್ರಾಹಕರ ಹೆಸರು", "order_id": "ಆರ್ಡರ್ ID",
        "customer_query": "ಗ್ರಾಹಕ ಪ್ರಶ್ನೆ", "customer_mood": "ಗ್ರಾಹಕ ಮನಸ್ಥಿತಿ", "respond": "ಉತ್ತರಿಸಿ",
        "general_header": "🤖 ಸಾಮಾನ್ಯ AI ಸಹಾಯಕ", "ask_anything": "ಏನಾದರೂ ಕೇಳಿ", "get_answer": "ಉತ್ತರ ಪಡೆಯಿರಿ",
        "chat_history": "ಚಾಟ್ ಇತಿಹಾಸ", "you": "ನೀವು", "ai": "AI",
        "speak": "🎤 ಮಾತನಾಡಿ", "listening": "ಕೇಳುತ್ತಿದೆ...", "speech_unsupported": "ಈ ಬ್ರೌಸರ್ ಸ್ಪೀಚ್ ಬೆಂಬಲಿಸುವುದಿಲ್ಲ",
        "cat_fashion": "ಫ್ಯಾಷನ್", "cat_electronics": "ಎಲೆಕ್ಟ್ರಾನಿಕ್ಸ್", "cat_home": "ಮನೆ", "cat_beauty": "ಸೌಂದರ್ಯ", "cat_grocery": "ಕಿರಾಣಿ",
        "fest_normal": "ಸಾಮಾನ್ಯ", "fest_diwali": "ದೀಪಾವಳಿ", "fest_sankranti": "ಸಂಕ್ರಾಂತಿ", "fest_christmas": "ಕ್ರಿಸ್ಮಸ್", "fest_eid": "ಈದ್",
        "mood_normal": "ಸಾಮಾನ್ಯ", "mood_angry": "ಕೋಪ", "mood_urgent": "ತುರ್ತು",
        "product_desc": "ಭಾರತೀಯ ಗ್ರಾಹಕರಿಗೆ ಉನ್ನತ ಗುಣಮಟ್ಟದ {product}.\n\nವರ್ಗ: {category}",
        "campaign_tpl": "🔥 {festival} ಆಫರ್\n\nಇಂದು {product} ಖರೀದಿಸಿ.\n\nಸೀಮಿತ ಸ್ಟಾಕ್.\n\nಈಗ ಖರೀದಿಸಿ!",
        "premium": "ಪ್ರೀಮಿಯಂ {product}", "tags": "#trending #meesho",
        "greeting": "ನಮಸ್ಕಾರ 👋\n\nನಾನು ಇವುಗಳನ್ನು ಹೇಳಬಹುದು:\n• ವ್ಯಾಪಾರ\n• ಹಣಕಾಸು\n• ಮಾರ್ಕೆಟಿಂಗ್\n• AI\n• ತಂತ್ರಜ್ಞಾನ\n• GST\n• ಸ್ಟಾರ್ಟಪ್",
        "fallback": "ಕ್ಷಮಿಸಿ.\n\nಇವುಗಳ ಬಗ್ಗೆ ಕೇಳಿ:\n• ಲಾಭ\n• ಆದಾಯ\n• ಮಾರ್ಕೆಟಿಂಗ್\n• GST\n• ಸ್ಟಾರ್ಟಪ್\n• ವ್ಯಾಪಾರ\n• AI",
        "schemes_header": "🏛 ಸರ್ಕಾರಿ ಯೋಜನೆಗಳ ಏಜೆಂಟ್",
        "schemes_ask": "ವ್ಯಾಪಾರಕ್ಕಾಗಿ ಸರ್ಕಾರಿ ಯೋಜನೆಗಳ ಬಗ್ಗೆ ಕೇಳಿ",
        "schemes_greeting": "ನಮಸ್ಕಾರ 👋\n\nನಾನು ಇವುಗಳಲ್ಲಿ ಸಹಾಯ ಮಾಡಬಹುದು:\n• ಮುದ್ರಾ ಸಾಲ\n• PMEGP\n• ಸ್ಟ್ಯಾಂಡ್-ಅಪ್ ಇಂಡಿಯಾ\n• ಉದ್ಯಮ್ / MSME ನೋಂದಣಿ\n• ಸ್ಟಾರ್ಟಪ್ ಇಂಡಿಯಾ\n• CGTMSE\n• MSME ಸಮಾಧಾನ\n• ರಫ್ತು ಪ್ರಯೋಜನಗಳು",
        "schemes_fallback": "ಕ್ಷಮಿಸಿ, ಈ ಯೋಜನೆ ಲಭ್ಯವಿಲ್ಲ.\n\nಇವುಗಳ ಬಗ್ಗೆ ಕೇಳಿ:\n• ಮುದ್ರಾ\n• PMEGP\n• ಸ್ಟ್ಯಾಂಡ್-ಅಪ್ ಇಂಡಿಯಾ\n• ಉದ್ಯಮ್\n• ಸ್ಟಾರ್ಟಪ್ ಇಂಡಿಯಾ",
    },
}

SUPPORT_RESPONSES = {
    "English": {"order": "Your order is in transit and will arrive within 2 days.", "refund": "Your refund request has been initiated.", "cancel": "Your cancellation request has been received.", "payment": "Your payment was processed successfully.", "default": "Thank you for contacting Customer Support."},
    "Hindi": {"order": "आपका ऑर्डर 2 दिनों में पहुंच जाएगा।", "refund": "आपकी रिफंड प्रक्रिया शुरू कर दी गई है।", "cancel": "आपका रद्दीकरण अनुरोध प्राप्त हुआ।", "payment": "आपका भुगतान सफलतापूर्वक पूरा हुआ।", "default": "भारत कॉमर्स सहायता से संपर्क करने के लिए धन्यवाद।"},
    "Telugu": {"order": "మీ ఆర్డర్ 2 రోజుల్లో చేరుతుంది.", "refund": "మీ రీఫండ్ ప్రక్రియ ప్రారంభించబడింది.", "cancel": "మీ రద్దు అభ్యర్థన స్వీకరించబడింది.", "payment": "మీ చెల్లింపు విజయవంతమైంది.", "default": "భారత్ కామర్స్‌ను సంప్రదించినందుకు ధన్యవాదాలు."},
    "Tamil": {"order": "உங்கள் ஆர்டர் 2 நாட்களில் வரும்.", "refund": "உங்கள் பணம் திருப்பி வழங்கும் செயல்முறை தொடங்கியது.", "cancel": "உங்கள் ரத்து கோரிக்கை பெறப்பட்டது.", "payment": "உங்கள் கட்டணம் வெற்றிகரமாக முடிந்தது.", "default": "பாரத் காமர்ஸ் ஆதரவை தொடர்பு கொண்டதற்கு நன்றி."},
    "Kannada": {"order": "ನಿಮ್ಮ ಆರ್ಡರ್ 2 ದಿನಗಳಲ್ಲಿ ತಲುಪುತ್ತದೆ.", "refund": "ನಿಮ್ಮ ಮರುಪಾವತಿ ಪ್ರಕ್ರಿಯೆ ಪ್ರಾರಂಭವಾಗಿದೆ.", "cancel": "ನಿಮ್ಮ ರದ್ದತಿ ವಿನಂತಿ ಸ್ವೀಕರಿಸಲಾಗಿದೆ.", "payment": "ನಿಮ್ಮ ಪಾವತಿ ಯಶಸ್ವಿಯಾಗಿದೆ.", "default": "ಭಾರತ್ ಕಾಮರ್ಸ್ ಬೆಂಬಲವನ್ನು ಸಂಪರ್ಕಿಸಿದ್ದಕ್ಕಾಗಿ ಧನ್ಯವಾದಗಳು."},
}

INTENT_KEYWORDS = {
    "order": ["order", "delivery", "track", "shipment", "ऑर्डर", "डिलीवरी", "ఆర్డర్", "డెలివరీ", "ஆர்டர்", "டெலிவரி", "ಆರ್ಡರ್", "ವಿತರಣೆ"],
    "refund": ["refund", "money back", "return money", "रिफंड", "पैसा वापस", "రీఫండ్", "తిరిగి", "பணம் திருப்பி", "ரீபண்ட்", "ಮರುಪಾವತಿ", "ಹಣ ಹಿಂತಿರುಗಿ"],
    "cancel": ["cancel", "cancellation", "रद्द", "कैंसल", "రద్దు", "கேன்சல்", "ரத்து", "ರದ್ದು", "ಕ್ಯಾನ್ಸಲ್"],
    "payment": ["payment", "paid", "pay", "upi", "भुगतान", "पेमेंट", "చెల్లింపు", "பேமெண்ட்", "கட்டணம்", "ಪಾವತಿ", "ಯುಪಿಐ"],
}

GREETING_WORDS = ["hi", "hello", "hey", "namaste", "नमस्ते", "నమస్కారం", "வணக்கம்", "ನಮಸ್ಕಾರ", "good morning", "good evening"]

KNOWLEDGE = {
    "profit": "Profit = Revenue − Expenses\n\nWays to increase profit:\n• Increase sales\n• Reduce expenses\n• Improve retention\n• Optimize inventory",
    "revenue": "Revenue is total income from sales.\nFormula: Revenue = Price × Quantity",
    "pricing": "Selling Price = (Cost + Shipping) × (1 + Profit Margin%)",
    "inventory": "Inventory Tips:\n• Maintain reorder level\n• Forecast demand\n• Avoid overstocking\n• Monitor fast-moving items",
    "marketing": "Marketing Strategies:\n• WhatsApp Marketing\n• Instagram Reels\n• Influencer Marketing\n• Festival Offers\n• SEO",
    "finance": "Financial Metrics:\n• Revenue\n• Profit\n• Cash Flow\n• Operating Cost\n• ROI",
    "gst": "GST slabs in India:\n5% | 12% | 18% | 28%",
    "startup": "Build a startup:\n1. Find problem\n2. Build solution\n3. Validate market\n4. Launch\n5. Scale",
    "ai": "AI helps in:\n• Marketing\n• Customer support\n• Finance\n• Analytics\n• Automation",
    "business": "Growth strategies:\n• Increase retention\n• Expand products\n• Reduce costs\n• Improve marketing",
    "technology": "Popular tech:\n• Python\n• Streamlit\n• AI/ML\n• Cloud\n• Data Science",
    "sales": "Increase sales:\n• Discounts\n• Referrals\n• Social media\n• Better service",
}

TOPIC_KEYWORDS = {
    "profit": ["profit", "margin", "earn", "लाभ", "మార్జిన్", "லாபம்", "ಲಾಭ"],
    "revenue": ["revenue", "income", "sales amount", "आय", "ఆదాయం", "வருவாய்", "ಆದಾಯ"],
    "pricing": ["price", "pricing", "cost", "मूल्य", "ధర", "விலை", "ಬೆಲೆ"],
    "inventory": ["inventory", "stock", "warehouse", "स्टॉक", "ఇన్వెంటరీ", "சரக்கு", "ಇನ್ವೆಂಟರಿ"],
    "marketing": ["marketing", "campaign", "ads", "advertise", "मार्केटिंग", "మార్కెటింగ్", "சந்தைப்படுத்தல்", "ಮಾರ್ಕೆಟಿಂಗ್"],
    "finance": ["finance", "financial", "cash flow", "वित्त", "ఫైనాన్స్", "நிதி", "ಹಣಕಾಸು"],
    "gst": ["gst", "tax", "vat", "कर", "పన్ను", "வரி", "ತೆರಿಗೆ"],
    "startup": ["startup", "founder", "launch", "स्टार्टअप", "స్టార్టప్", "ஸ்டார்ட்அப்", "ಸ್ಟಾರ್ಟಪ್"],
    "ai": ["ai", "artificial intelligence", "machine learning", "ml", "कृत्रिम बुद्धिमत्ता"],
    "business": ["business", "growth", "expand", "व्यापार", "వ్యాపారం", "வணிகம்", "ವ್ಯಾಪಾರ"],
    "technology": ["technology", "tech", "software", "python", "तकनीक", "టెక్నాలజీ", "தொழில்நுட்பம்", "ತಂತ್ರಜ್ಞಾನ"],
    "sales": ["sales", "sell", "customers", "बिक्री", "అమ్మకాలు", "விற்பனை", "ಮಾರಾಟ"],
}

SCHEME_KEYWORDS = {
    "mudra": ["mudra", "mudra loan", "shishu", "kishore", "tarun", "मुद्रा", "ముద్రా", "முத்ரா", "ಮುದ್ರಾ"],
    "pmegp": ["pmegp", "employment generation", "रोजगार", "ఉద్యోగ", "வேலைவாய்ப்பு", "ಉದ್ಯೋಗ"],
    "standup": ["stand up", "standup", "stand-up india", "स्टैंड अप", "స్టాండ్ అప్", "ஸ்டாண்ட் அப்", "ಸ್ಟ್ಯಾಂಡ್ ಅಪ್"],
    "udyam": ["udyam", "msme", "udyog", "उद्यम", "ఉద్యమ్", "உத்யம்", "ಉದ್ಯಮ್", "registration", "पंजीकरण"],
    "startup": ["startup india", "dpiit", "स्टार्टअप", "స్టార్టప్", "ஸ்டார்ட்அப்", "ಸ್ಟಾರ್ಟಪ್", "tax exemption"],
    "cgtmse": ["cgtmse", "credit guarantee", "collateral free", "बिना जमानत", "హామీ", "உத்தரவாதம்", "ಖಾತರಿ"],
    "samadhaan": ["samadhaan", "samadhan", "payment delay", "बकाया", "చెల్లింపు ఆలస్యం", "தாமதம்", "ವಿಳಂಬ"],
    "export": ["export", "epcg", "meis", "roodtep", "निर्यात", "ఎగుమతి", "ஏற்றுமதி", "ರಫ್ತು"],
    "pmfme": ["pmfme", "food processing", "खाद्य प्रसंस्करण", "ఆహార పరిశోధన", "உணவு பதப்படுத்துதல்", "ಆಹಾರ ಸಂಸ್ಕರಣೆ"],
    "clcss": ["clcss", "capital subsidy", "technology upgrade", "सब्सिडी", "సబ్సిడీ", "உதவித்தொகை", "ಸಬ್ಸಿಡಿ"],
}

SCHEME_KNOWLEDGE = {
    "English": {
        "mudra": "Pradhan Mantri Mudra Yojana (PMMY)\n\n• Collateral-free loans for micro/small businesses\n• Shishu: up to ₹50,000\n• Kishore: ₹50,001 – ₹5 lakh\n• Tarun: ₹5,00,001 – ₹10 lakh\n• Apply via banks, NBFCs, or MFIs\n• Use for working capital, equipment, or expansion",
        "pmegp": "Prime Minister Employment Generation Programme (PMEGP)\n\n• Subsidy for new micro-enterprises\n• General category: 15–25% subsidy in urban/rural areas\n• Special categories: higher subsidy\n• Max project cost: ₹50 lakh (manufacturing) / ₹20 lakh (service)\n• Apply through KVIC / DIC / State agencies",
        "standup": "Stand-Up India Scheme\n\n• Bank loans ₹10 lakh – ₹1 crore\n• For SC/ST and women entrepreneurs\n• Greenfield enterprise in manufacturing, services, or trading\n• Composite loan (term loan + working capital)\n• Apply at any scheduled commercial bank",
        "udyam": "Udyam / MSME Registration\n\n• Free online registration at udyamregistration.gov.in\n• Benefits: easier loans, subsidies, govt tenders, priority sector lending\n• Classified by investment & turnover (Micro / Small / Medium)\n• Udyam certificate required for many schemes\n• No renewal fee",
        "startup": "Startup India Initiative\n\n• DPIIT recognition for eligible startups\n• Tax benefits (Section 80-IAC) for 3 years\n• Self-certification for labour & environment laws\n• Fast-track patent filing with fee rebate\n• Apply at startupindia.gov.in",
        "cgtmse": "CGTMSE (Credit Guarantee Fund)\n\n• Collateral-free credit guarantee for MSMEs\n• Covers loans up to ₹2 crore (higher for specific cases)\n• Guarantee fee borne partly by govt\n• Helps new businesses without property collateral\n• Availed through member banks/NBFCs",
        "samadhaan": "MSME Samadhaan Portal\n\n• For delayed payments from buyers (beyond 45 days)\n• MSMEs file complaint online\n• Facilitation Council resolves disputes\n• Helps recover outstanding dues from large companies\n• Portal: msme.gov.in / Samadhaan",
        "export": "Export Benefits for MSMEs\n\n• RoDTEP: refund of embedded duties on exports\n• EPCG: duty-free import of capital goods\n• Market Access Initiative for trade fairs\n• Export credit at concessional rates via ECGC\n• IEC code required from DGFT",
        "pmfme": "PM Formalisation of Micro Food Enterprises (PMFME)\n\n• Support for food processing micro units\n• Seed capital, branding, and marketing assistance\n• Focus on local food products and FPOs\n• Apply through state nodal agencies",
        "clcss": "CLCSS – Credit Linked Capital Subsidy\n\n• 15% capital subsidy on technology upgradation\n• For MSME manufacturing units\n• Max subsidy ₹1 crore per unit\n• Promotes modern machinery and productivity\n• Through banks linked with MSME Ministry",
    },
    "Hindi": {
        "mudra": "प्रधानमंत्री मुद्रा योजना (PMMY)\n\n• सूक्ष्म/लघु व्यवसायों के लिए बिना जमानत ऋण\n• शिशु: ₹50,000 तक | किशोर: ₹5 लाख तक | तरुण: ₹10 लाख तक\n• बैंक, NBFC या MFI से आवेदन करें",
        "pmegp": "प्रधानमंत्री रोजगार सृजन कार्यक्रम (PMEGP)\n\n• नए सूक्ष्म उद्यमों के लिए सब्सिडी\n• सामान्य: 15–25% | विशेष श्रेणी: अधिक सब्सिडी\n• KVIC / DIC के माध्यम से आवेदन",
        "standup": "स्टैंड-अप इंडिया योजना\n\n• ₹10 लाख – ₹1 करोड़ बैंक ऋण\n• SC/ST और महिला उद्यमियों के लिए\n• विनिर्माण, सेवा या व्यापार में नया व्यवसाय",
        "udyam": "उद्यम / MSME पंजीकरण\n\n• मुफ्त ऑनलाइन पंजीकरण: udyamregistration.gov.in\n• ऋण, सब्सिडी और सरकारी टेंडर में लाभ\n• Micro / Small / Medium वर्गीकरण",
        "startup": "स्टार्टअप इंडिया\n\n• DPIIT मान्यता\n• 3 साल कर छूट (धारा 80-IAC)\n• पेटेंट पर छूट\n• startupindia.gov.in पर आवेदन",
        "cgtmse": "CGTMSE – ऋण गारंटी फंड\n\n• MSME के लिए बिना जमानत ऋण गारंटी\n• ₹2 करोड़ तक कवरेज\n• सदस्य बैंकों के माध्यम से",
        "samadhaan": "MSME समाधान पोर्टल\n\n• 45 दिन से अधिक भुगतान विलंब पर शिकायत\n• बकाया राशि वसूली में मदद\n• msme.gov.in पर दर्ज करें",
        "export": "निर्यात लाभ\n\n• RoDTEP: निर्यात पर शुल्क वापसी\n• EPCG: पूंजीगत वस्तुओं पर शुल्क छूट\n• DGFT से IEC कोड आवश्यक",
        "pmfme": "PMFME – खाद्य प्रसंस्करण योजना\n\n• सूक्ष्म खाद्य इकाइयों को सहायता\n• ब्रांडिंग और विपणन सहायता",
        "clcss": "CLCSS – पूंजी सब्सिडी योजना\n\n• तकनीक उन्नयन पर 15% सब्सिडी\n• विनिर्माण MSME के लिए",
    },
    "Telugu": {
        "mudra": "ప్రధానమంత్రి ముద్రా యోజన (PMMY)\n\n• చిన్న వ్యాపారాలకు హామీ లేని రుణాలు\n• శిశు: ₹50,000 | కిశోర్: ₹5 లక్షలు | తరుణ్: ₹10 లక్షలు\n• బ్యాంకులు/NBFC ద్వారా దరఖాస్తు",
        "pmegp": "PMEGP – ఉద్యోగ సృష్టి పథకం\n\n• కొత్త సూక్ష్మ యూనిట్లకు సబ్సిడీ\n• KVIC / DIC ద్వారా దరఖాస్తు",
        "standup": "స్టాండ్-అప్ ఇండియా\n\n• ₹10 లక్ష – ₹1 కోటి రుణం\n• SC/ST మరియు మహిళా వ్యవస్థాపకులకు",
        "udyam": "ఉద్యమ్ / MSME నమోదు\n\n• ఉచిత ఆన్‌లైన్ నమోదు: udyamregistration.gov.in\n• రుణాలు, సబ్సిడీలు, ప్రభుత్వ టెండర్లు",
        "startup": "స్టార్టప్ ఇండియా\n\n• DPIIT గుర్తింపు\n• 3 సంవత్సరాల పన్ను ప్రయోజనాలు\n• startupindia.gov.in",
        "cgtmse": "CGTMSE – క్రెడిట్ గ్యారంటీ\n\n• హామీ లేని MSME రుణాలకు మద్దతు\n• ₹2 కోటి వరకు",
        "samadhaan": "MSME సమాధాన్\n\n• 45 రోజులకు మించి చెల్లింపు ఆలస్యం ఫిర్యాదు\n• బకాయిల వసూలుకు సహాయం",
        "export": "ఎగుమతి ప్రయోజనాలు\n\n• RoDTEP, EPCG\n• DGFT నుండి IEC కోడ్ అవసరం",
        "pmfme": "PMFME – ఆహార ప్రాసెసింగ్\n\n• సూక్ష్మ ఆహార యూనిట్లకు మద్దతు",
        "clcss": "CLCSS – క్యాపిటల్ సబ్సిడీ\n\n• టెక్నాలజీ అప్‌గ్రేడ్‌కు 15% సబ్సిడీ",
    },
    "Tamil": {
        "mudra": "பிரதமர் முத்ரா திட்டம் (PMMY)\n\n• சிறு வணிகங்களுக்கு இணையிலா கடன்\n• ஷிஷு: ₹50,000 | கிஷோர்: ₹5 லட்சம் | தருண்: ₹10 லட்சம்",
        "pmegp": "PMEGP – வேலைவாய்ப்பு திட்டம்\n\n• புதிய நுண் நிறுவனங்களுக்கு மானியம்\n• KVIC / DIC வழியாக விண்ணப்பம்",
        "standup": "ஸ்டாண்ட்-அப் இந்தியா\n\n• ₹10 லட்சம் – ₹1 கோடி கடன்\n• SC/ST மற்றும் பெண் தொழில்முனைவோருக்கு",
        "udyam": "உத்யம் / MSME பதிவு\n\n• இலவச ஆன்லைன் பதிவு: udyamregistration.gov.in\n• கடன், மானியம், அரசு டெண்டர் நன்மைகள்",
        "startup": "ஸ்டார்ட்அப் இந்தியா\n\n• DPIIT அங்கீகாரம்\n• 3 ஆண்டு வரி சலுகை\n• startupindia.gov.in",
        "cgtmse": "CGTMSE – கடன் உத்தரவாதம்\n\n• இணையிலா MSME கடனுக்கு ஆதரவு\n• ₹2 கோடி வரை",
        "samadhaan": "MSME சமாதான்\n\n• 45 நாட்களுக்கு மேல் கட்டண தாமத புகார்\n• நிலுவைத் தொகை வசூல் உதவி",
        "export": "ஏற்றுமதி சலுகைகள்\n\n• RoDTEP, EPCG\n• DGFT இலிருந்து IEC குறியீடு தேவை",
        "pmfme": "PMFME – உணவு பதப்படுத்துதல்\n\n• நுண் உணவு நிறுவனங்களுக்கு ஆதரவு",
        "clcss": "CLCSS – மூலதன மானியம்\n\n• தொழில்நுட்ப மேம்பாட்டுக்கு 15% மானியம்",
    },
    "Kannada": {
        "mudra": "ಪ್ರಧಾನಮಂತ್ರಿ ಮುದ್ರಾ ಯೋಜನೆ (PMMY)\n\n• ಸೂಕ್ಷ್ಮ ವ್ಯಾಪಾರಗಳಿಗೆ ಖಾತರಿ ರಹಿತ ಸಾಲ\n• ಶಿಶು: ₹50,000 | ಕಿಶೋರ್: ₹5 ಲಕ್ಷ | ತರುಣ್: ₹10 ಲಕ್ಷ",
        "pmegp": "PMEGP – ಉದ್ಯೋಗ ಸೃಷ್ಟಿ ಯೋಜನೆ\n\n• ಹೊಸ ಸೂಕ್ಷ್ಮ ಘಟಕಗಳಿಗೆ ಸಬ್ಸಿಡಿ\n• KVIC / DIC ಮೂಲಕ ಅರ್ಜಿ",
        "standup": "ಸ್ಟ್ಯಾಂಡ್-ಅಪ್ ಇಂಡಿಯಾ\n\n• ₹10 ಲಕ್ಷ – ₹1 ಕೋಟಿ ಸಾಲ\n• SC/ST ಮತ್ತು ಮಹಿಳಾ ಉದ್ಯಮಿಗಳಿಗೆ",
        "udyam": "ಉದ್ಯಮ್ / MSME ನೋಂದಣಿ\n\n• ಉಚಿತ ಆನ್‌ಲೈನ್ ನೋಂದಣಿ: udyamregistration.gov.in\n• ಸಾಲ, ಸಬ್ಸಿಡಿ, ಸರ್ಕಾರಿ ಟೆಂಡರ್ ಪ್ರಯೋಜನಗಳು",
        "startup": "ಸ್ಟಾರ್ಟಪ್ ಇಂಡಿಯಾ\n\n• DPIIT ಗುರುತಿನ\n• 3 ವರ್ಷ ತೆರಿಗೆ ಪ್ರಯೋಜನಗಳು\n• startupindia.gov.in",
        "cgtmse": "CGTMSE – ಸಾಲ ಖಾತರಿ\n\n• ಖಾತರಿ ರಹಿತ MSME ಸಾಲಕ್ಕೆ ಬೆಂಬಲ\n• ₹2 ಕೋಟಿ ವರೆಗೆ",
        "samadhaan": "MSME ಸಮಾಧಾನ\n\n• 45 ದಿನಗಳಿಗಿಂತ ಹೆಚ್ಚು ಪಾವತಿ ವಿಳಂಬ ದೂರು\n• ಬಾಕಿ ವಸೂಲಿಗೆ ಸಹಾಯ",
        "export": "ರಫ್ತು ಪ್ರಯೋಜನಗಳು\n\n• RoDTEP, EPCG\n• DGFT ನಿಂದ IEC ಕೋಡ್ ಅಗತ್ಯ",
        "pmfme": "PMFME – ಆಹಾರ ಸಂಸ್ಕರಣೆ\n\n• ಸೂಕ್ಷ್ಮ ಆಹಾರ ಘಟಕಗಳಿಗೆ ಬೆಂಬಲ",
        "clcss": "CLCSS – ಬಂಡವಾಳ ಸಬ್ಸಿಡಿ\n\n• ತಂತ್ರಜ್ಞಾನ ನವೀಕರಣಕ್ಕೆ 15% ಸಬ್ಸಿಡಿ",
    },
}


def t(key, lang, **kwargs):
    text = UI[lang].get(key, UI["English"][key])
    return text.format(**kwargs) if kwargs else text


def detect_support_intent(query):
    q = query.lower()
    scores = {intent: sum(1 for kw in kws if kw in q) for intent, kws in INTENT_KEYWORDS.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "default"


def find_topic(query):
    q = query.lower()
    for topic, keywords in TOPIC_KEYWORDS.items():
        if any(kw in q for kw in keywords):
            return topic
    all_kw = [(kw, topic) for topic, kws in TOPIC_KEYWORDS.items() for kw in kws]
    best = process.extractOne(q, [x[0] for x in all_kw], scorer=fuzz.partial_ratio)
    if best and best[1] >= 70:
        return next(topic for kw, topic in all_kw if kw == best[0])
    best = process.extractOne(q, list(KNOWLEDGE.keys()), scorer=fuzz.partial_ratio)
    return best[0] if best and best[1] >= 65 else None


def find_scheme(query):
    q = query.lower()
    scores = {scheme: sum(1 for kw in kws if kw in q) for scheme, kws in SCHEME_KEYWORDS.items()}
    best = max(scores, key=scores.get)
    if scores[best] > 0:
        return best
    all_kw = [(kw, scheme) for scheme, kws in SCHEME_KEYWORDS.items() for kw in kws]
    match = process.extractOne(q, [x[0] for x in all_kw], scorer=fuzz.partial_ratio)
    if match and match[1] >= 70:
        return next(scheme for kw, scheme in all_kw if kw == match[0])
    match = process.extractOne(q, list(SCHEME_KEYWORDS.keys()), scorer=fuzz.partial_ratio)
    return match[0] if match and match[1] >= 65 else None


def answer_scheme(query, lang):
    q = query.lower().strip()
    if any(g in q for g in GREETING_WORDS) or any(w in q for w in ["scheme", "yojana", "योजना", "పథక", "திட்ட", "ಯೋಜನೆ"]):
        if not find_scheme(q):
            return t("schemes_greeting", lang)
    scheme = find_scheme(q)
    if scheme:
        return SCHEME_KNOWLEDGE[lang].get(scheme, SCHEME_KNOWLEDGE["English"][scheme])
    return t("schemes_fallback", lang)


def safe_calc(expr):
    expr = expr.strip()
    if not re.fullmatch(r"[\d\s+\-*/().]+", expr):
        return None
    try:
        return str(eval(expr, {"__builtins__": {}}, {}))
    except Exception:
        return None


def speech_input(lang, label):
    if st.button(label, key=f"mic_{lang}_{label}"):
        code = LANG_CODES[lang]
        result = st_javascript(f"""
            await new Promise((resolve) => {{
                const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
                if (!SR) {{ resolve(""); return; }}
                const r = new SR();
                r.lang = "{code}";
                r.interimResults = false;
                r.maxAlternatives = 1;
                let done = false;
                r.onresult = (e) => {{ if (!done) {{ done = true; resolve(e.results[0][0].transcript); }} }};
                r.onerror = () => {{ if (!done) {{ done = true; resolve(""); }} }};
                r.onend = () => {{ if (!done) {{ done = true; resolve(""); }} }};
                r.start();
                setTimeout(() => {{ try {{ r.stop(); }} catch(e) {{}} }}, 12000);
            }})
        """)
        if result:
            st.session_state.speech_text = result
    return st.session_state.speech_text


# --- UI ---
if "language" not in st.session_state:
    st.session_state.language = "English"
language = st.sidebar.selectbox(
    UI[st.session_state.language]["language"], LANGS,
    index=LANGS.index(st.session_state.language), key="lang_select",
)
st.session_state.language = language
agent = st.sidebar.selectbox(t("choose_agent", language), AGENT_KEYS, format_func=lambda k: t(f"agent_{k}", language))

st.title(t("title", language))
st.subheader(t("subtitle", language))

if agent == "dashboard":
    st.header(t("dash_header", language))
    c1, c2 = st.columns(2)
    with c1:
        products = st.number_input(t("products", language), value=100)
        revenue = st.number_input(t("revenue", language), value=100000)
    with c2:
        profit = st.number_input(t("profit", language), value=30000)
        orders = st.number_input(t("orders", language), value=500)
    st.subheader(t("upload_csv", language))
    file = st.file_uploader(t("upload_label", language), type=["csv"])
    if file:
        df = pd.read_csv(file)
        st.dataframe(df)
        if "Month" in df.columns and "Sales" in df.columns:
            st.line_chart(df.set_index("Month"))
    else:
        sales = pd.DataFrame({"Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"], "Sales": [20000, 35000, 30000, 45000, 55000, 65000]})
        m1, m2, m3, m4 = st.columns(4)
        m1.metric(t("products", language), products)
        m2.metric(t("revenue", language), f"₹{revenue:,}")
        m3.metric(t("profit", language), f"₹{profit:,}")
        m4.metric(t("orders", language), orders)
        st.line_chart(sales.set_index("Month"))

elif agent == "product":
    st.header(t("product_header", language))
    product = st.text_input(t("product_name", language))
    cats = ["fashion", "electronics", "home", "beauty", "grocery"]
    category = st.selectbox(t("category", language), cats, format_func=lambda c: t(f"cat_{c}", language))
    if st.button(t("generate_product", language)):
        st.success(t("product_generated", language))
        st.write(f"### {t('premium', language, product=product)}")
        st.write(t("product_desc", language, product=product, category=t(f"cat_{category}", language)))
        st.write(t("tags", language))

elif agent == "pricing":
    st.header(t("pricing_header", language))
    cost = st.number_input(t("cost", language), value=100)
    shipping = st.number_input(t("shipping", language), value=20)
    margin = st.slider(t("profit_pct", language), 10, 100, 30)
    if st.button(t("calculate", language)):
        selling = (cost + shipping) * (1 + margin / 100)
        st.success(t("price_result", language, price=selling))

elif agent == "inventory":
    st.header(t("inventory_header", language))
    stock = st.number_input(t("stock", language), value=100)
    daily = st.number_input(t("daily_sales", language), value=10)
    if st.button(t("forecast", language)):
        days = stock // daily if daily > 0 else 0
        st.metric(t("days_left", language), days)

elif agent == "marketing":
    st.header(t("marketing_header", language))
    product = st.text_input(t("product", language))
    fests = ["normal", "diwali", "sankranti", "christmas", "eid"]
    festival = st.selectbox(t("festival", language), fests, format_func=lambda f: t(f"fest_{f}", language))
    if st.button(t("generate_campaign", language)):
        campaign = t("campaign_tpl", language, festival=t(f"fest_{festival}", language), product=product)
        st.text_area(t("campaign", language), campaign, height=200)

elif agent == "finance":
    st.header(t("finance_header", language))
    revenue = st.number_input(t("revenue", language), value=50000)
    expense = st.number_input(t("expense", language), value=30000)
    if st.button(t("analyze", language)):
        profit = revenue - expense
        margin = profit / revenue * 100 if revenue > 0 else 0
        st.metric(t("profit", language), f"₹{profit}")
        st.metric(t("margin", language), f"{margin:.2f}%")

elif agent == "support":
    st.header(t("support_header", language))
    st.caption(t("speak", language))
    speech_input(language, t("speak", language))
    customer = st.text_input(t("customer_name", language))
    order = st.text_input(t("order_id", language))
    default_q = st.session_state.speech_text
    query = st.text_area(t("customer_query", language), value=default_q, key="support_query")
    moods = ["normal", "angry", "urgent"]
    mood = st.selectbox(t("customer_mood", language), moods, format_func=lambda m: t(f"mood_{m}", language))
    if st.button(t("respond", language)):
        intent = detect_support_intent(query)
        answer = SUPPORT_RESPONSES[language].get(intent, SUPPORT_RESPONSES[language]["default"])
        if mood == "urgent":
            answer = "⚡ " + answer
        elif mood == "angry":
            answer = "🙏 " + answer
        st.success(answer)

elif agent == "general":
    st.header(t("general_header", language))
    speech_input(language, t("speak", language))
    default_q = st.session_state.speech_text
    question = st.text_area(t("ask_anything", language), value=default_q, key="general_query")
    if st.button(t("get_answer", language)):
        q = question.lower().strip()
        answer = None
        if any(g in q for g in GREETING_WORDS):
            answer = t("greeting", language)
        if answer is None and re.search(r"[\d+\-*/]", q):
            math_expr = re.sub(r"[^0-9+\-*/().\s]", "", question)
            answer = safe_calc(math_expr)
        if answer is None:
            topic = find_topic(q)
            if topic:
                answer = KNOWLEDGE[topic]
        if answer is None:
            answer = t("fallback", language)
        hist = st.session_state.chat_history.setdefault(language, [])
        hist.append((t("you", language), question))
        hist.append((t("ai", language), answer))
        st.success(answer)
    st.divider()
    st.subheader(t("chat_history", language))
    for sender, msg in reversed(st.session_state.chat_history.get(language, [])):
        st.write(f"**{sender}:** {msg}")

elif agent == "schemes":
    st.header(t("schemes_header", language))
    speech_input(language, t("speak", language))
    default_q = st.session_state.speech_text
    question = st.text_area(t("schemes_ask", language), value=default_q, key="schemes_query")
    if st.button(t("get_answer", language), key="schemes_btn"):
        answer = answer_scheme(question, language)
        hist = st.session_state.scheme_chat_history.setdefault(language, [])
        hist.append((t("you", language), question))
        hist.append((t("ai", language), answer))
        st.success(answer)
    st.divider()
    st.subheader(t("chat_history", language))
    for sender, msg in reversed(st.session_state.scheme_chat_history.get(language, [])):
        st.write(f"**{sender}:** {msg}")
