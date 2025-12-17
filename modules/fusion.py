from modules.emotion_audio import detect_audio_emotion

def fuse_data(segments, speakers, video_path):
    enriched = []

    for seg in segments:
        start = seg["start"]
        text = seg["text"]

        speaker = "Speaker Unknown"
        for s in speakers:
            if s["start"] <= start <= s["end"]:
                speaker = s["speaker"]
                break

        emotion, tone, pace = detect_audio_emotion(text)

        enriched.append({
            "timestamp": start,
            "speaker": speaker,
            "text": text,
            "metadata": {
                "emotion": emotion,
                "tone": tone,
                "pace": pace
            }
        })

    return enriched
