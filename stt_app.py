import streamlit as st
import requests

st.set_page_config(page_title="Speech to Text", page_icon="🎙️", layout="centered")

st.title("🎙️ Speech to Text")
st.caption("Use your microphone or upload an audio file to convert it to text.")

# ---------------------------
# API Settings
# ---------------------------
with st.sidebar:
    st.header("⚙️ API Settings")
    api_url = st.text_input(
        "API URL",
        placeholder="http://your-server-ip:port/transcribe",
    )
    st.markdown("---")
    st.caption("Update the field name in the code to match your API.")

def send_to_stt_api(audio_bytes: bytes, filename: str = "audio.wav") -> str:
    """Send audio to the STT API and return the transcription."""
    if not api_url:
        st.error("Please enter the API URL in the sidebar.")
        return ""

    files = {"file": (filename, audio_bytes, "audio/wav")}

    try:
        with st.spinner("Converting audio to text..."):
            response = requests.post(api_url, files=files, timeout=60)

        response.raise_for_status()
        data = response.json()

        # Update the key below to match your API response format
        return data.get("text") or data.get("transcript") or str(data)

    except requests.exceptions.RequestException as e:
        st.error(f"An error occurred while connecting to the API: {e}")
        return ""


# ---------------------------
# Input Method
# ---------------------------
option = st.radio(
    "Choose an input method:",
    ["🎤 Record from Microphone", "📁 Upload Audio File"],
    horizontal=True,
)

audio_bytes = None
filename = "audio.wav"

if option == "🎤 Record from Microphone":
    audio_value = st.audio_input("Record your voice")
    if audio_value is not None:
        audio_bytes = audio_value.read()
        st.audio(audio_value)

else:
    uploaded_file = st.file_uploader(
        "Upload an audio file",
        type=["wav", "mp3", "m4a", "ogg", "flac"],
    )
    if uploaded_file is not None:
        audio_bytes = uploaded_file.read()
        filename = uploaded_file.name
        st.audio(uploaded_file)

# ---------------------------
# Submit Button
# ---------------------------
if audio_bytes:
    if st.button("🚀 Convert to Text", type="primary"):
        result_text = send_to_stt_api(audio_bytes, filename)

        if result_text:
            st.success("Transcription completed successfully! ✅")
            st.text_area(
                "Transcription",
                value=result_text,
                height=200,
            )