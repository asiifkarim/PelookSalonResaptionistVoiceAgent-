"""
Text-to-Speech module using gTTS (Google Text-to-Speech, free, requires internet).
Used in the Streamlit app to convert the agent's text response into playable audio.
"""

from gtts import gTTS


def synthesize_speech(text: str, filename: str = "temp_output.mp3") -> str:
    """
    Convert text into speech and save it as an audio file.

    Args:
        text (str): The text to convert to speech.
        filename (str): Output filename/path for the generated audio file.
                         Defaults to "temp_output.mp3".

    Returns:
        str: The path to the saved audio file.
    """
    tts = gTTS(text=text, lang='en')
    tts.save(filename)
    return filename