import whisper

model = whisper.load_model("base")

def transcribe_audio(audio_file):
    result = model.transcribe(
        audio_file,
        language="te",
        fp16=False
    )
    return result["text"]