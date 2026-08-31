"""
Speech-to-Text module using OpenAI Whisper (local, free, offline after model download).
Used in the Streamlit app to transcribe audio recorded via st.audio_input().
"""

import whisper

# Load the Whisper model once when this module is imported.
# "base" is a good balance of speed and accuracy for an MVP.
model = whisper.load_model("base")


def transcribe_audio(filepath: str) -> str:
    """
    Transcribe an audio file to text using Whisper.

    Args:
        filepath (str): Path to the audio file (.wav, .mp3, etc.) to transcribe.

    Returns:
        str: The transcribed text, stripped of leading/trailing whitespace.
             Returns an empty string if transcription fails or produces no text.
    """
    try:
        result = model.transcribe(filepath)
        return result["text"].strip()
    except Exception as e:
        print(f"Transcription error: {e}")
        return ""