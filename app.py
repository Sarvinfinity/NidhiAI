import os
import json
import config
from src.recorder import record_audio
from src.preprocess import preprocess_audio
from src.speech_to_text import transcribe_audio
from src.language_detect import detect_language
from src.text_normalizer import normalize_text
from src.intent_parser import parse_intent


def save_transcript(text, filename="output.txt"):
    path = os.path.join(config.TRANSCRIPT_FOLDER, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print("Transcript saved to:", path)


def save_json(data, filename="output.json"):
    path = os.path.join(config.JSON_FOLDER, filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print("JSON saved to:", path)


def main():
    audio_file = record_audio()
    processed_audio = preprocess_audio(audio_file, audio_file)

    # Speech to text
    text = transcribe_audio(processed_audio)
    print("Transcribed Text:", text)

    # Normalize
    normalized_text = normalize_text(text)
    print("Normalized Text:", normalized_text)

    # Language detect
    lang = detect_language(normalized_text)
    print("Detected Language:", lang)

    # Intent parsing
    intent_data = parse_intent(normalized_text)
    print("Intent Data:", intent_data)

    # Save transcript
    save_transcript(normalized_text)

    # Prepare JSON data
    json_data = {
        "intent": intent_data["intent"],
        "amount": intent_data["amount"],
        "date": intent_data["date"],
        "raw_text": text,
        "normalized_text": normalized_text,
        "language": lang
    }

    # Save JSON
    save_json(json_data)


if __name__ == "__main__":
    main()