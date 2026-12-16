import streamlit as st
from modules.letter_reader import render_letter_reader
from modules.form_assistant import render_form_assistant
from modules.schemes import render_schemes
from modules.voice_assistant import render_voice_assistant
from modules.common import apply_styles

st.set_page_config(page_title="Smart Rural AI Assistant", page_icon="🌾", layout="wide")
apply_styles()

if "page" not in st.session_state:
    st.session_state.page = "home"

def go(page):
    st.session_state.page = page

st.sidebar.title("🌾 Smart Rural AI")
st.sidebar.caption("தமிழில் எளிய டிஜிட்டல் உதவி")
pages = {
    "🏠 முகப்பு": "home",
    "📄 கடிதம் வாசிப்பான்": "letter",
    "📝 படிவ உதவியாளர்": "form",
    "🏛️ அரசு திட்டங்கள்": "schemes",
    "🎙️ குரல் உதவியாளர்": "voice",
}
for label, key in pages.items():
    if st.sidebar.button(label, use_container_width=True):
        go(key)

st.sidebar.divider()
st.sidebar.info("இந்த இணையதளம் உதவி மற்றும் வழிகாட்டலுக்காக. அதிகாரப்பூர்வ முடிவுகளுக்கு சம்பந்தப்பட்ட துறையை அணுகவும்.")

if st.session_state.page == "home":
    st.title("🌾 Smart Rural AI Assistant")
    st.subheader("கடிதங்களைப் புரிந்துகொள்ளவும், படிவங்களை நிரப்பவும், அரசு திட்டங்களை அறியவும் உதவும் தமிழ் இணையதளம்.")
    st.write("ஆங்கில ஆவணங்களை எளிய தமிழில் புரிந்துகொள்ளவும், குரல் வழிகாட்டுதலுடன் படிவங்களை நிரப்பவும் இங்கே தொடங்குங்கள்.")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("📄 கடிதம் வாசிக்க", use_container_width=True, type="primary"):
            go("letter"); st.rerun()
        if st.button("📝 படிவம் நிரப்ப உதவி", use_container_width=True):
            go("form"); st.rerun()
    with c2:
        if st.button("🏛️ அரசு திட்டங்கள் பார்க்க", use_container_width=True):
            go("schemes"); st.rerun()
        if st.button("🎙️ குரல் உதவியாளர்", use_container_width=True):
            go("voice"); st.rerun()
    st.divider()
    st.subheader("இந்த இணையதளத்தில் என்ன செய்யலாம்?")
    cards = [
        ("📄", "கடித வாசிப்பு", "படம் அல்லது PDF-இல் உள்ள எழுத்துகளை எடுத்து தமிழில் விளக்க உதவும்."),
        ("📝", "படிவ வழிகாட்டல்", "ஒவ்வொரு புலத்திலும் என்ன எழுத வேண்டும் என்று தமிழில் கூறும்."),
        ("🔊", "Listen and Show", "குரல் வழிகாட்டுதலுடன் தொடர்புடைய பகுதியை திரையில் காட்டும்."),
        ("🏛️", "அரசு திட்டங்கள்", "தமிழ்நாடு மற்றும் மத்திய அரசின் அதிகாரப்பூர்வ தளங்களுக்கு வழிகாட்டும்."),
    ]
    cols = st.columns(4)
    for col, (icon, title, desc) in zip(cols, cards):
        with col:
            st.markdown(f"### {icon} {title}")
            st.caption(desc)
    st.warning("தனிப்பட்ட ஆவணங்களில் ஆதார் எண், வங்கி கணக்கு எண், OTP, கடவுச்சொல் போன்ற ரகசிய விவரங்களை பகிர வேண்டாம். பதிவேற்றிய ஆவணங்களை சரிபார்த்து மட்டுமே பயன்படுத்தவும்.")
elif st.session_state.page == "letter":
    render_letter_reader()
elif st.session_state.page == "form":
    render_form_assistant()
elif st.session_state.page == "schemes":
    render_schemes()
elif st.session_state.page == "voice":
    render_voice_assistant()

st.divider()
st.caption("Smart Rural AI Assistant • தகவல் உதவி மட்டுமே; அரசு அலுவலகத்தின் அதிகாரப்பூர்வ சேவைக்கு மாற்றாகாது.")
