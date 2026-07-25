import yt_dlp
from pathlib import Path
from urllib.parse import urlparse

DOWNLOAD_DIR = Path("downloads")
DOWNLOAD_DIR.mkdir(exist_ok=True)

def validate_url(url: str) -> bool:
    """
    Validate whether the given URL is a valid YouTube URL.
    """

    parsed = urlparse(url)

    valid_domains = {
        "youtube.com",
        "www.youtube.com",
        "youtu.be",
        "m.youtube.com",
    }

    return parsed.netloc in valid_domains

def get_video_metadata(url: str) -> dict:
    """
    Fetch video metadata without downloading the video.
    """

    ydl_opts = {
        "quiet": True,
        "skip_download": True,
        "noplaylist": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:

        info = ydl.extract_info(url, download=False)

        return {
            "id": info.get("id"),
            "title": info.get("title"),
            "channel": info.get("uploader"),
            "duration": info.get("duration"),
            "upload_date": info.get("upload_date"),
            "thumbnail": info.get("thumbnail"),
        }

def download_audio(url: str):
    """
    Downloads the audio of the given url youtube video
    """

    ydl_opts = {
        "format":"bestaudio/best",
        "outtmpl" : str(DOWNLOAD_DIR / "%(id)s.%(ext)s"),
        "quiet": False,
        "noplaylist": True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url,download=True)

        return {
            "title": info.get("title"),
            "uploader": info.get("uploader"),
            "duration": info.get("duration"),
            "file_path" : ydl.prepare_filename(info)
        }

# video = download_audio("https://youtu.be/UF8uR6Z6KLc?si=Q4Lx9E8c55beR4N6")
