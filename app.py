import streamlit as st
import pandas as pd
from datetime import date
import os

st.set_page_config(page_title="DRUGNEX", page_icon="💊", layout="centered")

FILE = "drugnex_reports.csv"
if not os.path.exists(FILE):
    pd.DataFrame(columns=["Date","Lang","Type","Name","Initials","Age","College_Shop","Drug","Reaction","Serious","Phone"]).to_csv(FILE, index=False)

# --- LANGUAGE DICTIONARY ---
LANG = {
 "Tamil - தமிழ்": {"who":"Who Are You? / நீங்கள் யார்?","how_title":"📖 How to Fill Form? / எப்படி நிரப்புவது?",
  "how":"1. Patient full name vendaam, Initials mattum podunga (e.g. R.K)\n2. Marundhu peyar sariya eludhuga\n3. Enna nadandhadhu nu select pannunga\n4. SUBMIT click pannunga - 30 sec la mudiyum",
  "initials":"Patient Initials / நோயாளி முதல் எழுத்து *","age":"Age / வயது *","drug":"Drug Name / மருந்து பெயர் *",
  "reaction":"What Happened? / என்ன நடந்தது? *","date":"Date Started / எப்போது ஆரம்பித்தது?","serious":"Serious? / தீவிரமா?",
  "shop":"Your Shop / Hospital / PHC Name *","phone":"Your Phone","college":"College Name *","name":"Your Name *",
  "submit":"✅ SUBMIT REPORT / அனுப்புக","thanks":"Thank You! Report Saved. / நன்றி! பதிவு செய்யப்பட்டது.",
  "b1":"🩺 Healthcare Professional","b2":"👤 Patient / Public","b3":"🎓 Student / Faculty","b4":"🌿 AYUSH / Siddha"},
 "Telugu - తెలుగు": {"who":"Who Are You? / మీరు ఎవరు?","how_title":"📖 How to Fill? / ఫారం ఎలా నింపాలి?",
  "how":"1. Patient full name vaddu, Initials matrame (e.g. R.K)\n2. Medicine peru correct ga rayandi\n3. Emi jarigindo select cheyandi\n4. SUBMIT click cheyandi - 30 sec lo aipothundi",
  "initials":"Patient Initials / రోగి మొదటి అక్షరాలు *","age":"Age / వయస్సు *","drug":"Drug Name / మందు పేరు *",
  "reaction":"What Happened? / ఏమి జరిగింది? *","date":"Date Started / ఎప్పుడు మొదలైంది?","serious":"Serious? / తీవ్రమా?",
  "shop":"Your Shop / Hospital / PHC Name *","phone":"Your Phone","college":"College Name *","name":"Your Name *",
  "submit":"✅ SUBMIT / పంపించు","thanks":"Thank You! Report Saved. / ధన్యవాదాలు!",
  "b1":"🩺 Healthcare Professional","b2":"👤 Patient / Public","b3":"🎓 Student / Faculty","b4":"🌿 AYUSH / Siddha"},
 "Malayalam - മലയാളം": {"who":"Who Are You? / നിങ്ങൾ ആരാണ്?","how_title":"📖 How to Fill? / ഫോം എങ്ങനെ പൂരിപ്പിക്കാം?",
  "how":"1. Patient full name venda, Initials mathram (e.g. R.K)\n2. Marunninte peru sariyayi ezhuthuka\n3. Entha sambhavichu ennu select cheyyuka\n4. SUBMIT click cheyyuka - 30 sec il theerum",
  "initials":"Patient Initials / രോഗിയുടെ ആദ്യാക്ഷരം *","age":"Age / പ്രായം *","drug":"Drug Name / മരുന്നിന്റെ പേര് *",
  "reaction":"What Happened? / എന്ത് സംഭവിച്ചു? *","date":"Date Started / എപ്പോൾ തുടങ്ങി?","serious":"Serious? / ഗൗരവമാണോ?",
  "shop":"Your Shop / Hospital / PHC Name *","phone":"Your Phone","college":"College Name *","name":"Your Name *",
  "submit":"✅ SUBMIT / അയയ്ക്കുക","thanks":"Thank You! Report Saved. / നന്ദി!",
  "b1":"🩺 Healthcare Professional","b2":"👤 Patient / Public","b3":"🎓 Student / Faculty","b4":"🌿 AYUSH / Siddha"},
 "Kannada - ಕನ್ನಡ": {"who":"Who Are You? / ನೀವು ಯಾರು?","how_title":"📖 How to Fill? / ಫಾರ್ಮ್ ಹೇಗೆ ತುಂಬುವುದು?",
  "how":"1. Patient full name beda, Initials matra (e.g. R.K)\n2. Medicine hesaru sariyagi bariri\n3. Enu aytu antha select madi\n4. SUBMIT click madi - 30 sec nalli mugiyutte",
  "initials":"Patient Initials / ರೋಗಿಯ ಮೊದಲಕ್ಷರ *","age":"Age / ವಯಸ್ಸು *","drug":"Drug Name / ಔಷಧಿ ಹೆಸರು *",
  "reaction":"What Happened? / ಏನಾಯಿತು? *","date":"Date Started / ಯಾವಾಗ ಶುರುವಾಯಿತು?","serious":"Serious? / ಗಂಭೀರವಾ?",
  "shop":"Your Shop / Hospital / PHC Name *","phone":"Your Phone","college":"College Name *","name":"Your Name *",
  "submit":"✅ SUBMIT / ಕಳುಹಿಸಿ","thanks":"Thank You! Report Saved. / ಧನ್ಯವಾದಗಳು!",
  "b1":"🩺 Healthcare Professional","b2":"👤 Patient / Public","b3":"🎓 Student / Faculty","b4":"🌿 AYUSH / Siddha"},
 "Hindi - हिंदी": {"who":"Who Are You? / आप कौन हैं?","how_title":"📖 How to Fill? / फॉर्म कैसे भरें?",
  "how":"1. Patient ka full naam mat likhiye, sirf Initials (e.g. R.K)\n2. Dawa ka naam sahi likhiye\n3. Kya hua select kijiye\n4. SUBMIT dabaiye - 30 sec me ho jayega",
  "initials":"Patient Initials / मरीज के शुरुआती अक्षर *","age":"Age / उम्र *","drug":"Drug Name / दवा का नाम *",
  "reaction":"What Happened? / क्या हुआ? *","date":"Date Started / कब शुरू हुआ?","serious":"Serious? / गंभीर है?",
  "shop":"Your Shop / Hospital / PHC Name *","phone":"Your Phone","college":"College Name *","name":"Your Name *",
  "submit":"✅ SUBMIT / भेजें","thanks":"Thank You! Report Saved. / धन्यवाद!",
  "b1":"🩺 Healthcare Professional","b2":"👤 Patient / Public","b3":"🎓 Student / Faculty","b4":"🌿 AYUSH / Siddha"},
 "English": {"who":"Who Are You?","how_title":"📖 How to Fill Form?",
  "how":"1. Don't write patient full name, only Initials (e.g. R.K)\n2. Write correct Drug Name\n3. Select what happened\n4. Click SUBMIT - Done in 30 sec",
  "initials":"Patient Initials *","age":"Age *","drug":"Drug Name *",
  "reaction":"What Happened? *","date":"Date Started","serious":"Serious?",
  "shop":"Your Shop / Hospital / PHC Name *","phone":"Your Phone","college":"College Name *","name":"Your Name *",
  "submit":"✅ SUBMIT REPORT","thanks":"Thank You! Report Saved.",
  "b1":"🩺 Healthcare Professional","b2":"👤 Patient / Public","b3":"🎓 Student / Faculty","b4":"🌿 AYUSH / Siddha"},
}

st.title("💊 DRUGNEX")
st.markdown("**India's Simple ADR Reporting App | 6 Languages**")
st.markdown("Report in your language. We forward to PvPI, IPC Govt of India.")

# STEP 1 - LANGUAGE FIRST
lang_key = st.selectbox("🌐 Select Language / மொழி தேர்வு செய்க / भाषा चुनें", list(LANG.keys()))
T = LANG[lang_key]

st.divider()
# HOW TO FILL - EXTRA GUIDE
with st.expander(T["how_title"], expanded=True):
    st.write(T["how"])
    st.write("**Example:** Patient R.K, Age 45, Paracetamol 650, Rash, Date Today → SUBMIT")

# STEP 2 - 4 BUTTONS
choice = st.radio(T["who"], [T["b1"], T["b2"], T["b3"], T["b4"]])
st.divider()

col1, col2 = st.columns(2)
with col1:
    initials = st.text_input(T["initials"])
    age = st.number_input(T["age"], 0, 120, 30)
with col2:
    drug = st.text_input(T["drug"])
    reaction = st.selectbox(T["reaction"], ["Rash","Nausea","Headache","Dizziness","Vomiting","Breathing Problem","Swelling","Other"])
reaction_date = st.date_input(T["date"], date.today())
serious = st.radio(T["serious"], ["Mild","Serious - Hospital"], horizontal=True)

extra_name = ""; extra_college=""; phone=""
if "Healthcare" in choice or "🩺" in choice:
    extra_name = st.text_input(T["shop"]); phone = st.text_input(T["phone"])
elif "Patient" in choice or "👤" in choice:
    phone = st.text_input(T["phone"] + " (Optional)")
elif "Student" in choice or "🎓" in choice:
    extra_name = st.text_input(T["name"]); extra_college = st.text_input(T["college"]); phone = st.text_input("Roll No / Phone")
elif "AYUSH" in choice or "🌿" in choice:
    extra_name = st.selectbox("Medicine Type", ["Siddha","Ayurveda","Homeopathy","Unani"]); phone = st.text_input("Practitioner / Shop Name")

if st.button(T["submit"], use_container_width=True):
    if not initials or not drug:
        st.error("Please fill Initials and Drug Name")
    else:
        new = pd.DataFrame([{"Date":str(reaction_date),"Lang":lang_key,"Type":choice,"Name":extra_name,"Initials":initials,"Age":age,"College_Shop":extra_college if extra_college else extra_name,"Drug":drug,"Reaction":reaction,"Serious":serious,"Phone":phone}])
        pd.concat([pd.read_csv(FILE), new]).to_csv(FILE, index=False)
        st.success(T["thanks"]); st.balloons()
        if "Serious" in serious:
            st.warning("⚠️ SERIOUS: Forward SAME DAY to pvpi.ipc@gov.in + Call 1800-180-3024")

st.divider()
st.markdown("### 📊 Admin Dashboard - Only For You")
pwd = st.text_input("Admin Password", type="password")
if pwd == st.secrets["ADMIN_PASSWORD"]:
    df = pd.read_csv(FILE)
    st.write(f"Total: {len(df)} | Serious: {len(df[df['Serious'].str.contains('Serious', na=False)])}")
    st.dataframe(df, use_container_width=True)
    st.download_button("Download CSV for PvPI Email", df.to_csv(index=False), "drugnex_reports.csv", "text/csv")
