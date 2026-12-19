import os
from datetime import datetime
from gtts import gTTS

SUPPORTED_LANGUAGES = {
    "1": ("en", "English"),
    "2": ("hi", "Hindi"),
    "3": ("es", "Spanish"),
    "4": ("fr", "French"),
}


def generate_speech(text: str, lang_code: str = "en", slow: bool = False) -> str:
    """Convert input text into an MP3 audio file using Google Text-to-Speech."""
    os.makedirs("outputs", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = os.path.join("outputs", f"speech_{lang_code}_{timestamp}.mp3")

    tts = gTTS(text=text, lang=lang_code, slow=slow)
    tts.save(output_path)
    return output_path


def main() -> None:
    print("=== Text2Voice-AI | Python Text-to-Speech Converter ===")
    text = input("\nEnter the text you want to convert to audio:\n> ").strip()

    if not text:
        print("Error: Text cannot be empty.")
        return

    print("\nSelect Language:")
    for key, (_, name) in SUPPORTED_LANGUAGES.items():
        print(f"  {key}. {name}")

    choice = input("Choose option (1-4, default 1): ").strip() or "1"
    lang_code, lang_name = SUPPORTED_LANGUAGES.get(choice, ("en", "English"))

    speed_input = input("Slow speech mode? (y/n, default n): ").strip().lower()
    slow_mode = speed_input == "y"

    print(f"\nGenerating {lang_name} audio...")
    file_path = generate_speech(text=text, lang_code=lang_code, slow=slow_mode)
    print(f"Success! Audio saved to: {file_path}")


if __name__ == "__main__":
    main()