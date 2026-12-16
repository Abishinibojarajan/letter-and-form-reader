import streamlit as st
import json
from pathlib import Path
from modules.common import speak_tamil

DATA = Path(__file__).resolve().parent.parent / "data" / "schemes.json"

def render_schemes():
    st.title("🏛️ அரசு திட்டங்கள்")
    st.write("தமிழ்நாடு மற்றும் மத்திய அரசின் திட்டங்களைத் தேட அதிகாரப்பூர்வ தளங்களுக்கான வழிகாட்டி.")
    items = json.loads(DATA.read_text(encoding="utf-8"))
    q = st.text_input("தேட வேண்டிய சொல் (எ.கா. விவசாயம், கல்வி, பெண்கள்)")
    category = st.selectbox("வகை", ["அனைத்தும்"] + sorted(set(x["category"] for x in items)))
    filtered = [x for x in items if (category == "அனைத்தும்" or x["category"] == category)]
    if q:
        filtered = [x for x in filtered if q.lower() in (x["name"] + x["category"] + x["description"]).lower()]
    for item in filtered:
       with st.expander(f'{item["name"]} — {item["scope"]}'):
            st.write(item["description"])
            st.caption("வகை: " + item["category"])

            st.link_button(
            "🔗 அதிகாரப்பூர்வ இணையதளம்",
            item["url"],
            use_container_width=True
            )

            speak_tamil(item["description"])
    st.info("இந்த பதிப்பில் திட்ட விவரங்கள் முழுமையான அல்லது நேரடி eligibility database அல்ல. சமீபத்திய தகுதி, நன்மைகள், ஆவணங்கள் மற்றும் விண்ணப்ப காலக்கெடுவை அதிகாரப்பூர்வ தளத்தில் சரிபார்க்கவும்.")
    st.markdown("**அதிகாரப்பூர்வ தேடல் தளங்கள்:**")
    st.markdown("- [MyScheme – மத்திய அரசு மற்றும் மாநில திட்டங்கள்](https://www.myscheme.gov.in/)")
    st.markdown("- [தமிழ்நாடு அரசு திட்டங்கள்](https://www.tn.gov.in/scheme)")
