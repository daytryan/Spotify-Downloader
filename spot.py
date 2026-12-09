import os, sys
from ytmusicapi import YTMusic
from spotdl.providers.audio.ytmusic import YouTubeMusic
from spotdl.console import console_entry_point

# ponytail: spotdl 4.5.2 hardcodes YTMusic(language="de"), whose song search returns nothing -> slow YouTube fallback. Drop when spotdl fixes it.
YouTubeMusic._create_client = staticmethod(lambda: YTMusic(language="en"))

url = input("Paste Spotify playlist link: ").strip()
here = os.path.dirname(os.path.abspath(__file__))
sys.argv = ["spotdl", "download", url, "--format", "mp3", "--threads", "12", "--lyrics", "--print-errors",
            "--yt-dlp-args", "--js-runtimes node",
            "--output", os.path.join(here, "{list-name}", "{artists} - {title}.{output-ext}")]
console_entry_point()
