
from pathlib import Path
import yt_dlp

# Input playlist URL
playlist_url = "https://www.youtube.com/playlist?list=PLj3yHoINc17ve9DMQpyU_clEGETrKSrbD"

# Download location
output_folder = Path.home() / "Downloads" / "YouTube_MP3"
output_folder.mkdir(parents=True, exist_ok=True)

# Download settings
options = {
    "format": "bestaudio/best",
    "outtmpl": str(
        output_folder /
        "%(playlist_title)s" /
        "%(playlist_index)03d - %(title)s.%(ext)s"
    ),
    "postprocessors": [{
        "key": "FFmpegExtractAudio",
        "preferredcodec": "mp3",
        "preferredquality": "192",
    }],
    "noplaylist": False,
    "ignoreerrors": True,
    "windowsfilenames": True,
    "download_archive": str(
        output_folder / "download_history.txt"
    ),
}

# Start downloading
with yt_dlp.YoutubeDL(options) as ydl:
    ydl.download([playlist_url])

print("\nProcessing finished.")
print(f"Output location: {output_folder}")
