# Smart Rural AI Assistant

Tamil-first Streamlit website for document OCR, Tamil guidance, form preview, scheme links and Tamil text-to-speech.

## 1. Run locally

Install Python 3.10 or newer. Install Tesseract OCR with English and Tamil language data on your computer.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

If Tesseract is not detected on Windows, set its executable path in `modules/common.py` before deployment/testing, for example:
`pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"`

## 2. Optional AI explanation (Gemini)

Create an API key through Google's official AI developer platform. Do not put the key in source code or upload it to GitHub.

For local use create `.streamlit/secrets.toml`:
```toml
GEMINI_API_KEY = "YOUR_KEY_HERE"
```
This file is ignored by Git. For Streamlit Community Cloud, open app Settings → Secrets and add the same key there.

Without the key, OCR and basic fallback guidance still work; AI-generated explanations will not be available.

## 3. Deploy publicly (GitHub + Streamlit Community Cloud)

1. Extract this ZIP.
2. Create a **Public** repository on https://github.com/.
3. Upload the contents of this folder (not the ZIP itself) to the repository root.
4. Open https://share.streamlit.io/ and sign in with GitHub.
5. Choose **Create app** and select your repository, branch (`main`) and main file path (`app.py`).
6. Press **Deploy**. The app will receive a public `*.streamlit.app` URL.
7. If using Gemini, configure `GEMINI_API_KEY` in the app's Settings → Secrets. Never commit secrets.

## Included features

- Tamil-first navigation and responsive Streamlit layout.
- Image/PDF text extraction using Tesseract OCR and PyMuPDF.
- Optional Gemini-based Tamil explanation.
- Tamil speech output using gTTS (internet required).
- User-confirmed form detail preview and CSV download.
- Government scheme portal links and searchable starter information.
- Listen-and-show mode: choose one explanation line, display it with a visual highlight, and play the same line in Tamil speech. This is selectable line-by-line guidance, not automatic word-level synchronization.

## Important limitations

- OCR can misread low-quality images, handwriting, tables and complex layouts.
- This starter app does not submit government forms or make official eligibility decisions.
- Scheme records are links to official portals, not a complete live scheme database. Verify current details with the department.
- The form preview is a helper summary, not a guaranteed exact reproduction of any official form.
- Voice output needs internet. Offline support is limited; this version is primarily an online app.
- Streamlit Community Cloud has resource and usage limits. Large OCR models or heavy traffic may require a different host.
- Do not upload Aadhaar numbers, bank credentials, OTPs, passwords or other highly sensitive data. This app does not provide a secure document vault.

## Troubleshooting

- **OCR error:** Confirm Tesseract and Tamil language data are installed.
- **App deploy fails:** Check the deployment logs and ensure `app.py`, `requirements.txt`, and `packages.txt` are in the repository root.
- **AI explanation unavailable:** Check the Gemini key in Streamlit Secrets and confirm internet/API quota.
- **Tamil voice unavailable:** gTTS requires internet access; read the on-screen Tamil text instead.
