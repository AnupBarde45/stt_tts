import pyttsx3

def speak_text(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()  # Ensures engine is cleaned up

print("🔊 English TTS is ready. Type something and it will speak it out. Type 'exit' to quit.\n")

while True:
    text = input("📝 Enter English text: ").strip()
    if text.lower() == "exit":
        print("👋 Exiting...")
        break
    if text:
        speak_text(text)
