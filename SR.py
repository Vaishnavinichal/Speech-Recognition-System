import whisper
import sounddevice as sd
import soundfile as sf
import pyttsx3
import time
import os

# ---------------- CONFIG ----------------
SAMPLE_RATE = 16000
DURATION = 5
RECORDED_FILE = "input.wav"

model = whisper.load_model("base")  # multilingual, offline
engine = pyttsx3.init()

# ---------------- FUNCTIONS ----------------
def speak(text):
    print("SPEAK:", text)
    engine.say(text)
    engine.runAndWait()

def record_from_mic():
    speak("Please speak now")
    time.sleep(1)

    print("Recording from microphone...")
    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16"
    )
    sd.wait()

    sf.write(RECORDED_FILE, audio, SAMPLE_RATE)
    print("Recording saved as", RECORDED_FILE)
    return RECORDED_FILE

def recognize_audio(file_path):
    print("Processing file:", file_path)

    result = model.transcribe(file_path)

    text = result["text"].strip()
    language = result["language"]

    if not text:
        speak("I did not hear anything")
        return

    print("Detected language:", language)
    print("Detected text:", text)

    speak(text)

# ---------------- MAIN ----------------
print("Choose input method:")
print("1. Microphone")
print("2. Audio file")

choice = input("Enter 1 or 2: ").strip()

if choice == "1":
    audio_file = record_from_mic()
    recognize_audio(audio_file)

elif choice == "2":
    audio_file = input("Enter audio file path: ").strip().strip('"').strip("'")

    if not os.path.exists(audio_file):
        speak("File not found")
    else:
        recognize_audio(audio_file)

else:
    speak("Invalid choice")
