from aiml.services.analyzer import analyze_audio
from aiml.services.vad import is_audio_active

def process_audio(audio_bytes):
    try:
        activity = is_audio_active(audio_bytes)

        if not activity:
            return {"captured": False}

        result = analyze_audio(audio_bytes)

        return {
            "captured": True,
            "bpm": result.get("bpm", 100),
            "key": result.get("key", "C"),
            "mood": result.get("mood", "unknown"),
            "description": result.get("description", "audio detected")
        }

    except Exception as e:
        print("AI ERROR:", e)
        return {"captured": False}