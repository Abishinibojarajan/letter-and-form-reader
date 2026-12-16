from io import BytesIO
import streamlit as st
import html
from modules.common import extract_text, ai_explain, speak_tamil

def render_letter_reader():
    st.title("📄 கடிதம் வாசிப்பான்")
    st.write("வங்கி கடிதம், அரசு அறிவிப்பு, மின்சார கட்டணம் அல்லது பிற ஆவணங்களை படம்/PDF ஆக பதிவேற்றுங்கள்.")
    file = st.file_uploader("ஆவணத்தை பதிவேற்றவும்", type=["png","jpg","jpeg","webp","pdf"], key="letter_file")
    if file:
        if file.type != "application/pdf":
            st.image(file, caption="பதிவேற்றிய ஆவணம்", use_container_width=True)
        if st.button("🔍 ஆவணத்தை வாசிக்க", type="primary"):
            with st.spinner("ஆவணத்தை வாசிக்கிறது..."):
                try:
                    text = extract_text(file)
                    st.session_state.letter_text = text
                    st.session_state.pop("letter_explanation", None)
                    if not text.strip():
                        st.error("எழுத்துகளை கண்டறிய முடியவில்லை. தெளிவான படம் அல்லது PDF பதிவேற்றவும்.")
                except Exception as e:
                    st.error(f"ஆவணத்தை வாசிக்க முடியவில்லை: {e}")
    text = st.session_state.get("letter_text", "")
    if text:
        st.subheader("கண்டறியப்பட்ட எழுத்துகள்")
        st.text_area("OCR உரை", text, height=220)
        if st.button("தமிழில் எளிமையாக விளக்கவும்"):
            with st.spinner("விளக்கம் தயாராகிறது..."):
                st.session_state.letter_explanation = ai_explain(text, "letter")
        explanation = st.session_state.get("letter_explanation", "")
        if explanation:
            st.subheader("தமிழ் விளக்கம்")
            st.write(explanation)
            lines = [line.strip() for line in explanation.splitlines() if line.strip()]
            if lines:
                st.markdown("### 🔊 Listen and Show Mode")
                chosen = st.selectbox("கேட்க வேண்டிய விளக்கப் பகுதியைத் தேர்ந்தெடுக்கவும்", lines, key="letter_line")
                st.markdown(
                    '<div style="padding:14px;border:2px solid #2E7D32;border-radius:12px;background:#edf7e9;">'
                    + html.escape(chosen) + '</div>',
                    unsafe_allow_html=True
                )
                speak_tamil(chosen)
                st.caption("தேர்ந்தெடுத்த பகுதி திரையில் தெளிவாகக் காட்டப்பட்டு தமிழில் வாசிக்கப்படும்.")
    st.caption("குறிப்பு: OCR தவறாக எழுத்துகளைப் படிக்கலாம். முக்கியமான தகவல்களை மூல ஆவணத்துடன் ஒப்பிடுங்கள்.")
