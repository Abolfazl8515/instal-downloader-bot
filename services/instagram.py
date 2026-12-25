
import instaloader
import logging
import requests
from urllib.parse import urlsplit

logger = logging.getLogger(__name__)


def getInfoPost(url: str):
    try:
        # Parse URL
        parsed_url = urlsplit(url)

        # Validate Instagram domain
        if parsed_url.hostname not in ("instagram.com", "www.instagram.com"):
            raise ValueError("Invalid Instagram URL")

        # Extract path parts
        path_parts = parsed_url.path.strip("/").split("/")

        if len(path_parts) < 2:
            raise ValueError("Invalid Instagram post URL")

        media_type = path_parts[0].lower()
        shortcode = path_parts[1]

        if media_type not in ("p", "reels","reel", "tv"):
            raise ValueError("Unsupported Instagram media type")

        # Initialize Instaloader
        loader = instaloader.Instaloader()

        # Fetch post
        post = instaloader.Post.from_shortcode(
            loader.context,
            shortcode
        )

        return {
            "type": media_type,
            "shortcode": shortcode,
            "url": url,
            "caption": post.caption or "",
            "is_video": post.is_video,
            "media_url": post.video_url if post.is_video else post.url
        }

    except ValueError:
        raise

    except instaloader.exceptions.InstaloaderException as e:
        logger.error("Instaloader error: %s", e)
        return None

    except Exception as e:
        logger.exception("Unexpected error: %s", e)
        return None

import requests
from pathlib import Path


def downloadVideo(video_url: str, shortcode: str):
    downloads_dir = Path("downloads")
    downloads_dir.mkdir(exist_ok=True)

    file_path = downloads_dir / f"{shortcode}.mp4"

    response = requests.get(video_url, stream=True, timeout=300)
    response.raise_for_status()

    with open(file_path, "wb") as file:
        for chunk in response.iter_content(chunk_size=8192):
            if chunk:
                file.write(chunk)

    return file_path