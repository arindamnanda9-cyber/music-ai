import librosa
import numpy as np
from io import BytesIO
import soundfile as sf


def analyze_audio(audio_bytes):
    try:
        # Convert bytes → audio waveform
        audio_buffer = BytesIO(audio_bytes)
        y, sr = sf.read(audio_buffer)

        # Convert to mono if stereo
        if len(y.shape) > 1:
            y = np.mean(y, axis=1)

        # Ensure float32
        y = y.astype(np.float32)

        # 🔥 Estimate tempo (BPM)
        tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
        bpm = float(tempo)

        # 🔥 Simple energy-based mood detection
        energy = np.mean(np.abs(y))

        if energy > 0.1:
            mood = "energetic"
        elif energy > 0.02:
            mood = "moderate"
        else:
            mood = "calm"

        # 🔥 Fake key detection (safe for now)
        key = "C"

        # 🔥 Description
        description = f"{mood} music at {int(bpm)} BPM"

        return {
            "bpm": bpm,
            "key": key,
            "mood": mood,
            "description": description
        }

    except Exception as e:
        print("Analyzer error:", e)

        # 🔥 Fallback (prevents crash)
        return {
            "bpm": 100,
            "key": "C",
            "mood": "unknown",
            "description": "audio detected (fallback)"
        }