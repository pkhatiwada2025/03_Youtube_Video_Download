
from pathlib import Path
import yt_dlp

# Main storage location
BASE_FOLDER = Path.home() / "Downloads" / "Music Collection"

HISTORY_FOLDER = BASE_FOLDER / "Download_History"
HISTORY_FOLDER.mkdir(parents=True, exist_ok=True)

categories = {
    "1": "Japanese",
    "2": "English",
    "3": "Hindi",
    "4": "Nepali",
    "5": "Others"
}

qualities = {
    "1": "128",
    "2": "192",
    "3": "320"
}

while True:

    print("\n" + "=" * 45)
    print("       YOUTUBE MP3 DOWNLOADER V2.0")
    print("=" * 45)

    # Select download type
    print("\nDownload type:")
    print("1. Single video")
    print("2. Entire playlist")
    print("0. Exit")

    mode = input("Select option: ").strip()

    if mode == "0":
        break

    if mode not in ("1", "2"):
        print("Invalid option.")
        continue

    # Input URL
    url = input("\nPaste YouTube URL: ").strip()

    if not url.startswith(("https://", "http://")):
        print("Invalid URL.")
        continue

    # Select category
    print("\nSelect music category:")

    for key, value in categories.items():
        print(f"{key}. {value}")

    choice = input("Select category: ").strip()
    category = categories.get(choice, "Others")

    # Select audio quality
    print("\nAudio quality:")
    print("1. 128 kbps")
    print("2. 192 kbps (Recommended)")
    print("3. 320 kbps")

    choice = input("Select quality [2]: ").strip()
    quality = qualities.get(choice, "192")

    # Create destination folder
    output_folder = BASE_FOLDER / category
    output_folder.mkdir(parents=True, exist_ok=True)

    # Download history for each category
    archive_file = HISTORY_FOLDER / f"{category}.txt"

    options = {
        "format": "bestaudio/best",

        "outtmpl": str(
            output_folder /
            "%(title)s [%(id)s].%(ext)s"
        ),

        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": quality,
            },
            {
                "key": "FFmpegMetadata",
            }
        ],

        "noplaylist": mode == "1",
        "ignoreerrors": True,
        "windowsfilenames": True,
        "download_archive": str(archive_file),
        "overwrites": False,
    }

    print(f"\nCategory: {category}")
    print(f"Audio quality: {quality} kbps")
    print(f"Destination: {output_folder}")
    print("\nStarting download...\n")

    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            result = ydl.download([url])

        if result == 0:
            print("\nDownload completed successfully.")
        else:
            print("\nCompleted with some errors.")

    except Exception as e:
        print(f"\nError: {e}")

    again = input(
        "\nDownload more songs? (y/n): "
    ).strip().lower()

    if again != "y":
        break

print("\nProgram closed.")
