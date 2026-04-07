import whisper
import config
import os
import subprocess

# Explicitly set ffmpeg path
FFMPEG_PATH = r"C:\ffmpeg-8.1-essentials_build\bin\ffmpeg.exe"
FFPROBE_PATH = r"C:\ffmpeg-8.1-essentials_build\bin\ffprobe.exe"

os.environ["PATH"] += os.pathsep + r"C:\ffmpeg-8.1-essentials_build\bin"

# Test ffmpeg availability
try:
    subprocess.run([FFMPEG_PATH, "-version"], capture_output=True)
    print("FFmpeg detected")
except Exception as e:
    print("FFmpeg not found:", e)

model = whisper.load_model(config.MODEL_NAME)

def transcribe_audio(audio_path):
    print("Transcribing...")
    result = model.transcribe(audio_path)
    return result["text"]