import numpy as np

def detect_audio_emotion(text):
    text = text.lower()

    if any(word in text for word in ["excited", "happy", "great"]):
        return "Joy", "Enthusiastic", "Fast"
    elif any(word in text for word in ["sure", "confident"]):
        return "Confident", "Assured", "Normal"
    elif "?" in text:
        return "Curious", "Inquisitive", "Normal"
    else:
        return "Neutral", "Calm", "Normal"
