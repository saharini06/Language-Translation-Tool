import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import tempfile

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Smart Language Translator Pro",
    page_icon="🌍",
    layout="wide"
)
st.markdown("""
<style>

.stApp{
    background: linear-gradient(to right,#0f2027,#203a43,#2c5364);
}

h1{
    color:#FFFFFF !important;
    text-align:center;
    font-size:42px;
    font-weight:bold;
}

h2,h3,h4,h5,h6,p,label,span{
    color:#FFFFFF !important;
}

[data-testid="stSidebar"]{
    background:#1b2631;
}

</style>
""",unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------

if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.main{
    padding:2rem;
}

h1{
    color:#1f77b4;
    text-align:center;
}

.stButton>button{
    width:100%;
    border-radius:10px;
    height:50px;
    font-size:18px;
    font-weight:bold;
}

.stDownloadButton>button{
    width:100%;
    border-radius:10px;
    height:50px;
    background-color: #2196F3 !important;
    color: black !important;
    font-weight: bold !important;
}

.stDownloadButton > button p {
    color: black !important;
}

div[data-testid="stTextArea"] textarea{
    font-size:17px;
}
/* Button text */
.stButton > button {
    background-color: #4CAF50 !important;
    color: white !important;
    font-size: 16px !important;
    font-weight: bold !important;
    border-radius: 10px !important;
    border: none !important;
    padding: 10px 20px !important;
}

/* Button hover */
.stButton > button:hover {
    background-color: #45a049 !important;
    color: white !important;
}
/* Make all button text visible */
.stButton > button p {
    color: white !important;
    font-weight: bold !important;
}

.stDownloadButton > button p {
    color: white !important;
    font-weight: bold !important;
}

/* Make translated text black on white background */
textarea {
    color: black !important;
    background-color: white !important;
}
textarea {
    color: black !important;
    -webkit-text-fill-color: black !important;
}

[data-testid="stTextArea"] textarea {
    color: black !important;
    -webkit-text-fill-color: black !important;
    background-color: white !important;
}

[data-testid="stTextArea"] label {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.image("https://img.icons8.com/color/96/language.png", width=80)

    st.title("Smart Translator Pro")

    st.markdown("---")

    st.subheader("Features")

    st.write("🌍 Translate 15+ Languages")
    st.write("⚡ Fast Translation")
    st.write("🤖 Auto Detect")
    st.write("📥 Download Translation")
    st.write("🕒 Translation History")

    st.markdown("---")

    st.subheader("History")

    if len(st.session_state.history)==0:
        st.info("No history available")

    else:
        for item in st.session_state.history[-5:]:
            st.write("✅", item)

# ---------------- HEADER ----------------

st.title("🌍 Smart Language Translator Pro")

st.caption(
    "Translate text instantly with an AI-powered multilingual translator."
)

st.markdown("---")

# ---------------- LANGUAGES ----------------

languages = {

    "Auto Detect":"auto",

    "English":"en",

    "Tamil":"ta",

    "Hindi":"hi",

    "Malayalam":"ml",

    "Telugu":"te",

    "Kannada":"kn",

    "French":"fr",

    "German":"de",

    "Spanish":"es",

    "Italian":"it",

    "Portuguese":"pt",

    "Russian":"ru",

    "Japanese":"ja",

    "Korean":"ko",

    "Chinese":"zh-CN",

    "Arabic":"ar"

}

# ---------------- INPUT ----------------

left,right = st.columns(2)

with left:

    source = st.selectbox(
        "Source Language",
        list(languages.keys())
    )

with right:

    target = st.selectbox(
        "Target Language",
        list(languages.keys())[1:],
        index=1
    )

text = st.text_area(
    "Enter Text",
    height=220,
    placeholder="Type or paste your text here..."
)

st.progress(min(len(text)/500,1.0))

st.caption(f"Characters : {len(text)} / 500")

c1,c2,c3 = st.columns(3)

with c1:
    translate = st.button("🚀 Translate")

with c2:
    swap = st.button("🔄 Swap")

with c3:
    clear = st.button("🧹 Clear")
# ---------------- BUTTON FUNCTIONS ----------------

if swap:

    if source != "Auto Detect":

        temp = source
        source = target
        target = temp

        st.success("Languages swapped successfully!")

if translate:

    if text.strip() == "":

        st.warning("Please enter some text.")

    elif source == target:

        st.warning("Source and Target languages cannot be the same.")

    else:

        try:

            translator = GoogleTranslator(

                source=languages[source],

                target=languages[target]

            )

            translated = translator.translate(text)

            st.success("✅ Translation Completed Successfully!")

            st.markdown("## 📄 Translated Text")

            st.markdown(
                f"""
                <div style="
                    background-color:white;
                    color:black;
                    padding:15px;
                    border-radius:10px;
                    font-size:20px;
                    border:2px solid #cccccc;
                ">
                {translated}
                </div>
                """,
                unsafe_allow_html=True
            )


            # ---------- Text to Speech ----------
            try:
              tts = gTTS(text=translated, lang=languages[target])

              temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")

              tts.save(temp_file.name)

              with open(temp_file.name, "rb") as audio_file:
                audio_bytes = audio_file.read()

              st.markdown("### 🔊 Listen to Translation")
              st.audio(audio_bytes, format="audio/mp3")

            except Exception as e:
              st.error(f"TTS Error: {e}")

            st.download_button(

                "📥 Download Translation",

                translated,

                file_name="translated_text.txt",

                mime="text/plain"

            )
    

            history = f"{source} ➜ {target}"

            if history not in st.session_state.history:

                st.session_state.history.append(history)

        except Exception as e:

            st.error("Translation Failed")

            st.error(str(e))

if clear:

    st.session_state.history = []

    st.rerun()

st.markdown("---")

st.info(
    "Powered by Python • Streamlit • Google Translation Service"
)

st.caption(
    "Smart Language Translator Pro | CodeAlpha AI Internship Project"
)
# ---------------- PART C ----------------

import os

# Show statistics
st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.metric("Characters", len(text))

with col2:
    st.metric("Translations", len(st.session_state.history))

# Save history
if "translated" in locals():

    with st.expander("📜 Translation History"):

        for index, item in enumerate(st.session_state.history, start=1):
            st.write(f"{index}. {item}")

# Footer
st.markdown("---")

st.markdown(
    """
    <center>
    <h4>🌍 Smart Language Translator Pro</h4>
    <p>Built using Python • Streamlit • Deep Translator • gTTS</p>
    <p>CodeAlpha AI Internship Project</p>
    </center>
    """,
    unsafe_allow_html=True
)
