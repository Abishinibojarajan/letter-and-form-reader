from io import BytesIO
import streamlit as st
import pandas as pd
import html
from modules.common import extract_text, ai_explain, speak_tamil

def render_form_assistant():
    st.title("📝 படிவ உதவியாளர்")
    st.write("படிவத்தை பதிவேற்றி, ஒவ்வொரு புலத்திற்கும் தமிழ் வழிகாட்டுதலைப் பெறுங்கள்.")
    file = st.file_uploader("படிவப் படம் அல்லது PDF", type=["png","jpg","jpeg","webp","pdf"], key="form_file")
    if file:
        if file.type != "application/pdf":
            st.image(file, caption="பதிவேற்றிய படிவம்", use_container_width=True)
        if st.button("படிவத்தை ஆய்வு செய்", type="primary"):
            try:
                st.session_state.form_text = extract_text(file)
                st.session_state.pop("form_help", None)
            except Exception as e:
                st.error(f"படிவத்தை வாசிக்க முடியவில்லை: {e}")
    text = st.session_state.get("form_text", "")
    if text:
        st.subheader("கண்டறியப்பட்ட படிவ உரை")
        st.text_area("படிவத்தில் உள்ள உரை", text, height=180)
        if st.button("ஒவ்வொரு புலத்தையும் தமிழில் விளக்கு"):
            st.session_state.form_help = ai_explain(text, "form field guidance")
        if st.session_state.get("form_help"):
            st.subheader("தமிழ் வழிகாட்டுதல்")
            st.write(st.session_state.form_help)
            lines = [line.strip() for line in st.session_state.form_help.splitlines() if line.strip()]
            if lines:
                st.markdown("### 🔊 Listen and Show Mode")
                chosen = st.selectbox("வழிகாட்டுதலை ஒவ்வொன்றாகத் தேர்ந்தெடுக்கவும்", lines, key="form_guide_line")
                st.markdown(
                    '<div style="padding:14px;border:2px solid #2E7D32;border-radius:12px;background:#edf7e9;">'
                    + html.escape(chosen) + '</div>',
                    unsafe_allow_html=True
                )
                speak_tamil(chosen)
                st.caption("குரலில் கேட்கும் வழிகாட்டுதல் இதே நேரத்தில் பச்சை நிறத்தில் காட்டப்படும்.")
        st.divider()
        st.subheader("பயனர் உறுதிப்படுத்திய விவரங்களுடன் Filled-form Preview")
        st.caption("கீழே உள்ள விவரங்களை நீங்களே நிரப்பவும். இந்தப் பக்கம் அரசு படிவத்தின் அதிகாரப்பூர்வ வடிவத்தை மாற்றாது.")
        c1, c2 = st.columns(2)
        with c1:
            name = st.text_input("முழுப் பெயர்")
            dob = st.text_input("பிறந்த தேதி (தேவைப்பட்டால்)")
            phone = st.text_input("தொலைபேசி எண் (தேவைப்பட்டால்)")
        with c2:
            address = st.text_area("முகவரி")
            purpose = st.text_input("விண்ணப்பத்தின் நோக்கம் (தேவைப்பட்டால்)")
        confirmed = st.checkbox("நான் உள்ளிட்ட விவரங்களைச் சரிபார்த்துள்ளேன்.")
        if st.button("Preview உருவாக்கு", disabled=not confirmed):
            rows = [
                {"புலம்":"பெயர்","உள்ளிட்ட விவரம்":name},
                {"புலம்":"பிறந்த தேதி","உள்ளிட்ட விவரம்":dob},
                {"புலம்":"தொலைபேசி","உள்ளிட்ட விவரம்":phone},
                {"புலம்":"முகவரி","உள்ளிட்ட விவரம்":address},
                {"புலம்":"நோக்கம்","உள்ளிட்ட விவரம்":purpose},
            ]
            st.session_state.form_preview = pd.DataFrame(rows)
        if "form_preview" in st.session_state:
            st.dataframe(st.session_state.form_preview, use_container_width=True, hide_index=True)
            csv = st.session_state.form_preview.to_csv(index=False).encode("utf-8-sig")
            st.download_button("Preview விவரங்களை CSV ஆக பதிவிறக்கு", csv, "filled_form_preview.csv", "text/csv")
            st.warning("இந்த preview வழிகாட்டுதலுக்கானது. இறுதி அரசு படிவத்தில் சரியான இடங்களில் விவரங்களைச் சேர்த்து, சமர்ப்பிக்கும் முன் சரிபார்க்கவும்.")
