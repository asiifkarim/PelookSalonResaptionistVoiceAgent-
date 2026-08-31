# app.py
import streamlit as st
import tempfile
import os
from voice.listen import transcribe_audio
from voice.speak import synthesize_speech
from agent import get_agent_response

st.set_page_config(page_title="Pelooks Voice Agent", page_icon="💇")

st.title("💇 Pelooks AI Receptionist")
st.write("Speak to book an appointment or ask about our salon services!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        if msg["role"] == "assistant" and "audio" in msg:
            st.audio(msg["audio"], format="audio/mp3")

st.divider()

# Voice input widget
audio_value = st.audio_input("🎤 Tap to record your question")

if audio_value is not None:
    # Save recorded audio to a temp file for Whisper
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
        tmp_file.write(audio_value.read())
        temp_audio_path = tmp_file.name

    # Transcribe
    with st.spinner("Transcribing..."):
        user_text = transcribe_audio(temp_audio_path)

    os.remove(temp_audio_path)

    if user_text:
        # Show user message
        st.session_state.messages.append({"role": "user", "content": user_text})
        with st.chat_message("user"):
            st.write(user_text)

        # Get agent response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response_text = get_agent_response(user_text)

            with st.spinner("Generating voice response..."):
                audio_path = synthesize_speech(response_text)

            st.write(response_text)
            st.audio(audio_path, format="audio/mp3", autoplay=True)

        st.session_state.messages.append({
            "role": "assistant",
            "content": response_text,
            "audio": audio_path
        })
    else:
        st.warning("Couldn't understand the audio. Please try again.")

# Sidebar
with st.sidebar:
    st.header("💡 Try asking:")
    st.markdown("""
    - What are your hours?
    - How much is a haircut?
    - I'd like to book a manicure for tomorrow at 2 PM
    - What services do you offer?
    """)
    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = []
        st.rerun()