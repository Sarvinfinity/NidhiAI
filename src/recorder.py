import sounddevice as sd
from scipy.io.wavfile import write
import numpy as np
import os
import config

def record_audio(filename="recorded.wav"):
    print("Recording...")

    recording = sd.rec(
        int(config.DURATION * config.SAMPLE_RATE),
        samplerate=config.SAMPLE_RATE,
        channels=1,
        dtype='float32'
    )
    sd.wait()

    # Convert float32 → int16
    recording_int16 = np.int16(recording * 32767)

    filepath = os.path.join(config.AUDIO_INPUT_FOLDER, filename)
    write(filepath, config.SAMPLE_RATE, recording_int16)

    print("Audio saved to:", filepath)
    return filepath