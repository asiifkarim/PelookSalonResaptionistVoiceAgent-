# main.py
from voice.listen import listen_and_transcribe
from voice.speak import speak
from agent import get_agent_response

def main():
    speak("Hi! Thanks for calling Pelooks Salon. How can I help you today?")
    
    while True:
        user_input = listen_and_transcribe(duration=5)
        
        if not user_input:
            speak("Sorry, I didn't catch that. Could you repeat?")
            continue
        
        if any(word in user_input.lower() for word in ["bye", "goodbye", "hang up", "exit"]):
            speak("Thanks for calling Pelooks! Have a great day.")
            break
        
        response = get_agent_response(user_input)
        speak(response)

if __name__ == "__main__":
    main()