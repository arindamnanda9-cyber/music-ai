from io import BytesIO

import librosa
import numpy as np
import soundfile as sf


def bytes_to_numpy(audio_bytes):
    """Convert audio bytes into a mono NumPy array sampled at 22050 Hz."""
    try:
        # Wrap the raw bytes so soundfile can read them like a file.
        audio_file = BytesIO(audio_bytes)

        # Read the audio data and its original sample rate.
        audio_data, sample_rate = sf.read(audio_file)

        # Convert the audio data to a NumPy array.
        audio_array = np.array(audio_data)

        # If the audio has two channels, average them to create mono audio.
        if audio_array.ndim == 2:
            audio_array = audio_array.mean(axis=1)

        # Resample the audio to 22050 Hz.
        audio_array = librosa.resample(
            audio_array,
            orig_sr=sample_rate,
            target_sr=22050,
        )

        # Return the final NumPy array.
        return audio_array

    except Exception as error:
        # If anything goes wrong, print the error and return None safely.
        print(f"Error processing audio bytes: {error}")
        return None
