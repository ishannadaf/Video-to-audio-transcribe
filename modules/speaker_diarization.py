# from pyannote.audio import Pipeline
# pipeline = Pipeline.from_pretrained("pyannote/speaker-diarization")

# def diarize(audio_path):
#     diarization = pipeline(audio_path)
#     speaker_segments = []

#     for turn, _, speaker in diarization.itertracks(yield_label=True):
#         speaker_segments.append({
#             "start": turn.start,
#             "end": turn.end,
#             "speaker": speaker
#         })

#     return speaker_segments

def diarize(audio_path):
    return [{
        "start": 0,
        "end": 10**9,
        "speaker": "Speaker 1"
    }]