import streamlit as st
from gtts import gTTS
from io import BytesIO
import os

def apply_styles():
    st.markdown("""
    <style>
    .stApp { background-color: #fbfcf7; }
    .block-container { padding-top: 1.5rem; max-width: 1150px; }
    div.stButton > button { min-height: 3rem; border-radius: 12px; font-weight: 600; }
    [data-testid="stMetric"] { background: #f0f5e9; padding: 12px; border-radius: 12px; }
    </style>
    """, unsafe_allow_html=True)

def speak_tamil(text, label="🔊 தமிழில் கேட்க"):
    if not text or not text.strip():
        st.info("வாசிக்க உரை இல்லை.")
        return
    try:
        audio = BytesIO()
        gTTS(text=text[:4500], lang="ta").write_to_fp(audio)
        audio.seek(0)
        st.audio(audio, format="audio/mp3")
    except Exception:
        st.warning("குரல் உருவாக்க இணைய இணைப்பு தேவை. உரையை தமிழில் படிக்கலாம்.")

def extract_text(uploaded_file):
    name = uploaded_file.name.lower()
    data = uploaded_file.getvalue()
    if name.endswith(".pdf"):
        import fitz
        doc = fitz.open(stream=data, filetype="pdf")
        text = "\n".join(page.get_text() for page in doc)
        if text.strip():
            return text
        # OCR scanned PDF pages
        from PIL import Image
        import pytesseract
        from io import BytesIO
        chunks = []
        for page in doc:
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
            img = Image.open(BytesIO(pix.tobytes("png")))
            chunks.append(pytesseract.image_to_string(img, lang="eng+tam"))
        return "\n".join(chunks)
    from PIL import Image
    import pytesseract
    img = Image.open(BytesIO(data))
    return pytesseract.image_to_string(img, lang="eng+tam")

def ai_explain(text, task="letter"):
    api_key = None
    try:
        api_key = st.secrets.get("GEMINI_API_KEY", None)
    except Exception:
        api_key = os.getenv("GEMINI_API_KEY")
    if api_key:
        try:
            from google import genai
            client = genai.Client(api_key=api_key)
            prompt = (
                "You are a careful Tamil-language public information assistant. "
                "Explain only what is present in the supplied document. Do not guess missing details. "
                "Warn the user to verify legal, financial, deadlines and eligibility information with the issuing office. "
                "Use simple spoken Tamil. Highlight dates, amounts and actions if present.\n\n"
                f"Task: {task}\nDocument text:\n{text[:12000]}"
            )
            response = client.models.generate_content(model="gemini-2.0-flash", contents=prompt)
            return response.text
        except Exception as e:
            st.warning(f"AI சேவை இப்போது கிடைக்கவில்லை. அடிப்படை வழிகாட்டல் காட்டப்படுகிறது. ({type(e).__name__})")
    return (
        "ஆவணத்தில் இருந்து எழுத்துகள் எடுக்கப்பட்டுள்ளன. கீழே உள்ள உரையை கவனமாகப் படிக்கவும். "
        "முக்கியமான தேதி, தொகை அல்லது கடைசி நாள் இருந்தால் சம்பந்தப்பட்ட அலுவலகத்திடம் உறுதி செய்யவும். "
        "AI விளக்கத்தைப் பெற Gemini API key-ஐ Streamlit Secrets-ல் அமைக்கலாம்.\n\n"
        + text[:5000]
    )
