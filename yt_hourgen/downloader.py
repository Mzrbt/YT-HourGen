import os

import yt_dlp


def download_video(
    url: str, format_type: str = "mp4", output_dir: str = "assets"
) -> str:
    output_template = os.path.join(output_dir, '%(title).50s.%(ext)s')

    if format_type == "mp3":
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': output_template,
            'noplaylist': True,
            'extractor_args': {'youtube': {'player_client': ['default']}},
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        }
    else:
        ydl_opts = {
            'format': 'bestvideo+bestaudio',
            'merge_output_format': 'mp4',
            'outtmpl': output_template,
            'noplaylist': True,
            'extractor_args': {'youtube': {'player_client': ['default']}},
        }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        if info.get("filepath"):
            return info["filepath"]

        filename = ydl.prepare_filename(info)
        if format_type == "mp3":
            filename = os.path.splitext(filename)[0] + ".mp3"
        return filename
