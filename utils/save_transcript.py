import os

def save_transcript(video_title, transcript):

    os.makedirs("transcripts", exist_ok=True)

    filename = "".join(
        c for c in video_title
        if c.isalnum() or c in (" ", "_", "-")
    ).rstrip()

    file_path = os.path.join("transcripts", filename + ".txt")

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(transcript)

    return file_path