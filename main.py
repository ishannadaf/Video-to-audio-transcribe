from modules.audio_extractor import extract_audio
from modules.transcription import transcribe_audio
from modules.speaker_diarization import diarize
from modules.emotion_audio import detect_audio_emotion
from modules.utils import format_timestamp
import os

VIDEO_PATH = "sample.mp4"
OUTPUT_TXT = "output/enriched_transcript.txt"

def main():
    os.makedirs("output", exist_ok=True)

    print("🔹Extracting audio...")
    audio_path = extract_audio(VIDEO_PATH)

    print("🔹Transcribing...")
    segments = transcribe_audio(audio_path)

    print("🔹Speaker diarization...")
    speakers = diarize(audio_path)

    print("🔹Generating formatted transcript...")

    with open(OUTPUT_TXT, "w", encoding="utf-8") as f:
        for seg in segments:
            timestamp = format_timestamp(seg["start"])
            text = seg["text"].strip()

            emotion, tone, pace = detect_audio_emotion(text)

            speaker = speakers[0]["speaker"]

            f.write(
                f'[{timestamp}] {speaker}: "{text}"\n'
                f'[Emotion: {emotion}, Tone: {tone}]\n\n'
            )

    print("✅ SUCCESS")
    print(f"📄 Output saved at: {OUTPUT_TXT}")

if __name__ == "__main__":
    main()