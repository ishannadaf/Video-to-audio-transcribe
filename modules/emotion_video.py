import cv2
from deepface import DeepFace

def analyze_video(video_path, timestamp):
    cap = cv2.VideoCapture(video_path)
    cap.set(cv2.CAP_PROP_POS_MSEC, timestamp * 1000)

    ret, frame = cap.read()
    cap.release()

    if not ret:
        return "Unknown"

    try:
        analysis = DeepFace.analyze(frame, actions=["emotion"], enforce_detection=False)
        return analysis[0]["dominant_emotion"]
    except:
        return "Neutral"
