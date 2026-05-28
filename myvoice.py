import sounddevice as sd
import soundfile as sf
import os

SAMPLE_RATE = 44100
DURATION = 4  # seconds per recording
OUTPUT_DIR = "voice_clips"

os.makedirs(OUTPUT_DIR, exist_ok=True)

CLIPS = {
    "good_morning": "Good morning sir, how can I help you?",
    "good_afternoon": "Good afternoon sir, how can I help you?",
    "good_evening": "Good evening sir, how can I help you?",
    "good_night": "Good night sir, working late?",
    "ready": "I am ready, how can I help you?",
    "sleep": "Ok sir, you can call me anytime.",
    "goodbye": "Goodbye sir, have a great day!",
}

def record_clip(name: str, prompt: str):
    filepath = os.path.join(OUTPUT_DIR, f"{name}.wav")
    print(f"\n🎙️  Recording: '{prompt}'")
    print(f"   Press ENTER when ready, then speak clearly for {DURATION} seconds...")
    input()

    print("   ● Recording...")
    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16"
    )
    sd.wait()
    sf.write(filepath, audio, SAMPLE_RATE)
    print(f"   ✔ Saved → {filepath}")

if __name__ == "__main__":
    print("=" * 50)
    print("  LUX Voice Recorder")
    print("  Record your own greetings for the assistant")
    print("=" * 50)

    for name, prompt in CLIPS.items():
        record_clip(name, prompt)

    print("\n✅ All voice clips recorded and saved to:", OUTPUT_DIR)
    print("   You can now run LUX and it will use your voice!")