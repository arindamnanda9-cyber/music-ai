from pathlib import Path
import sys


PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from aiml.main_ai import process_audio


# Path to the sample WAV file.
SAMPLE_AUDIO_PATH = Path(__file__).parent / "sample.wav"


def main():
    # Open the sample audio file in binary mode.
    with open(SAMPLE_AUDIO_PATH, "rb") as audio_file:
        # Read the full file as bytes.
        audio_bytes = audio_file.read()

    # Process the audio bytes.
    result = process_audio(audio_bytes)

    # Print the final result.
    print(result)


if __name__ == "__main__":
    main()
