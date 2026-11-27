import argparse
import os

from yt_hourgen.downloader import download_video
from yt_hourgen.looper import loop_video

ASSETS_DIR = "assets"
DEFAULT_OUTPUT_DIR = os.environ.get("YT_HOURGEN_OUTPUT_DIR", ASSETS_DIR)


def main():
    parser = argparse.ArgumentParser(
        description="Generate a 1-hour version of a YouTube video (mp3 or mp4)."
    )
    parser.add_argument("url", help="YouTube video URL")
    parser.add_argument(
        "-f", "--format",
        choices=["mp3", "mp4"],
        default="mp4",
        help="Output format: mp3 (audio only) or mp4 (video). Default: mp4"
    )
    parser.add_argument(
        "-d", "--duration",
        type=int,
        default=3600,
        help="Target the duration in seconds. Default: 3600s (= 1 hour)"
    )
    parser.add_argument(
        "--download-only",
        action="store_true",
        help="Download the audio as MP3 without creating a looped file"
    )
    parser.add_argument(
        "-o", "--output-dir",
        default=DEFAULT_OUTPUT_DIR,
        help=f"Directory for downloaded and generated files. Default: {DEFAULT_OUTPUT_DIR}"
    )

    args = parser.parse_args()
    os.makedirs(args.output_dir, exist_ok=True)

    format_type = "mp3" if args.download_only else args.format

    print(
        f"\033[0;33m[INFO]\033[0m Downloading video from {args.url} in "
        f"{format_type.upper()} format..."
    )

    downloaded_path = download_video(args.url, format_type, args.output_dir)

    print(f"\033[0;33m[INFO]\033[0m Downloaded to: {downloaded_path}")
    if args.download_only:
        print(f"\033[0;32m[DONE]\033[0m Audio downloaded to: {downloaded_path}")
        return

    print(
        f"\033[0;33m[INFO]\033[0m Processing to create a "
        f"{args.duration}-seconds file..."
    )

    output_path = loop_video(
        downloaded_path,
        format_type,
        args.duration,
        args.output_dir,
    )

    print(
        f"\033[0;32m[DONE]\033[0m {args.duration}-seconds "
        f"{format_type.upper()} created at: {output_path}"
    )


if __name__ == "__main__":
    main()
