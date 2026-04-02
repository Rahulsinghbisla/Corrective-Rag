import streamlit as st
from streamlit_mic_recorder import mic_recorder
import speech_recognition as sr
import tempfile

st.title("Voice + Chat Input")


# Text chat input
text = st.chat_input("Type or use mic...")

# Mic button
audio = mic_recorder(
    start_prompt="🎤",
    stop_prompt="⏹️",
    just_once=True,
    key="mic"
)

def speech_to_text(audio_bytes):
    r = sr.Recognizer()
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as f:
        f.write(audio_bytes)
        path = f.name

    with sr.AudioFile(path) as source:
        audio_data = r.record(source)
        return r.recognize_google(audio_data)

# If mic used
if audio:
    try:
        voice_text = speech_to_text(audio["bytes"])
        st.chat_message("user").write(voice_text)
    except:
        st.error("Could not recognize voice")

# If typed
if text:
    st.chat_message("user").write(text)
