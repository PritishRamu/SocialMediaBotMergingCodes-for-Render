from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
import subprocess
import uuid
import os

app = FastAPI()

@app.post("/merge")
async def merge_video_audio(video: UploadFile = File(...), audio: UploadFile = File(...)):
    # Create unique filenames
    video_filename = f"{uuid.uuid4()}.mp4"
    audio_filename = f"{uuid.uuid4()}.mp3"
    output_filename = f"merged_{uuid.uuid4()}.mp4"

    # Save uploaded files
    with open(video_filename, "wb") as f:
        f.write(await video.read())
    with open(audio_filename, "wb") as f:
        f.write(await audio.read())

    # Merge using FFmpeg
    cmd = [
        "ffmpeg", "-i", video_filename, "-i", audio_filename,
        "-c:v", "copy", "-c:a", "aac", "-shortest", output_filename
    ]
    subprocess.run(cmd)

    # Clean up inputs
    os.remove(video_filename)
    os.remove(audio_filename)

    return FileResponse(output_filename, media_type="video/mp4", filename=output_filename)
