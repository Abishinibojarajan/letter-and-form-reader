
import streamlit as st
from io import BytesIO
from modules.common import speak_tamil

def render_voice_assistant():
    st.title("🎙️ தமிழ் குரல் உதவியாளர்")
    st.write("உங்கள் கேள்வியை தமிழில் எழுதலாம் அல்லது microphone மூலம் பதிவு செய்யலாம்.")
    audio = st.audio_input("🎤 தமிழில் கேள்வியைப் பதிவு செய்யவும்")
    spoken_text = ""
    if audio is not None:
        try:
            import speech_recognition as sr
            recognizer = sr.Recognizer()
            with sr.AudioFile(BytesIO(audio.getvalue())) as source:
                recording = recognizer.record(source)
            spoken_text = recognizer.recognize_google(recording, language="ta-IN")
            st.success("கண்டறிந்த கேள்வி: " + spoken_text)
        except Exception:
            st.warning("குரலை உரையாக மாற்ற முடியவில்லை. இணைய இணைப்பைச் சரிபார்த்து மீண்டும் முயற்சிக்கவும் அல்லது கீழே தட்டச்சு செய்யவும்.")
    question = st.text_area("உங்கள் கேள்வி", value=spoken_text, placeholder="எந்த ஆவணத்தை எப்படி புரிந்துகொள்வது?")
    if st.button("பதில் பெறுக", type="primary") and question.strip():
        answer = (
            "உங்கள் கேள்வி: " + question.strip() + "\n\n"
            "இந்த ஆரம்ப பதிப்பில் பொதுவான வழிகாட்டுதல் மட்டுமே வழங்கப்படுகிறது. "
            "குறிப்பிட்ட அரசு திட்டம் அல்லது ஆவண விவரங்களுக்கு அதிகாரப்பூர்வ இணையதளத்தைச் சரிபார்க்கவும். "
            "கடிதம் அல்லது படிவம் இருந்தால் அதற்கான பகுதியைத் திறந்து பதிவேற்றலாம்."
        )
        st.session_state.voice_answer = answer
    if st.session_state.get("voice_answer"):
        st.subheader("தமிழ் பதில்")
        st.write(st.session_state.voice_answer)
        speak_tamil(st.session_state.voice_answer)
    st.caption("குரல் உள்ளீடு Google speech recognition இணையச் சேவையைப் பயன்படுத்துகிறது; தமிழ் குரல் வெளியீடு gTTS மூலம் இயங்குகிறது.")
