import yt_dlp
import os

def download_audio(url):

    output_folder = "temp"

    os.makedirs(output_folder, exist_ok=True)

    output_path = os.path.join(output_folder, "%(title)s.%(ext)s")

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": output_path,
        "noplaylist": True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = ydl.prepare_filename(info)

    return filename