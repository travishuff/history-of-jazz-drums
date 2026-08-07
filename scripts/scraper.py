#!/usr/bin/env python3
"""Discover the audio tracks published by Texas State University."""

from __future__ import annotations

import re
import urllib.parse
import urllib.request
from typing import TypedDict

from bs4 import BeautifulSoup

PAGE_URL = "https://media.music.txst.edu/schoenberg/historyofdrums.html"


class Track(TypedDict):
    index: int
    title: str
    url: str
    filename: str


def _safe_stem(value: str) -> str:
    value = urllib.parse.unquote(value).rsplit(".", 1)[0]
    value = re.sub(r"[^\w\s-]", "", value, flags=re.UNICODE)
    return re.sub(r"\s+", "_", value).strip("_")


def fetch_tracks(page_url: str = PAGE_URL) -> list[Track]:
    """Fetch and parse every playable audio track from the archive page."""
    request = urllib.request.Request(
        page_url,
        headers={"User-Agent": "history-of-jazz-drums/1.0 (+educational archive tool)"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        content = response.read().decode(
            response.headers.get_content_charset() or "utf-8"
        )

    soup = BeautifulSoup(content, "html.parser")
    tracks: list[Track] = []
    seen_urls: set[str] = set()
    filename_sources: dict[str, str] = {}

    for audio in soup.find_all("audio"):
        source = audio.find("source", src=True)
        raw_src = source.get("src") if source else audio.get("src")
        if not raw_src:
            continue

        url = urllib.parse.urljoin(page_url, str(raw_src))
        if url in seen_urls:
            continue
        seen_urls.add(url)

        filename = urllib.parse.unquote(
            urllib.parse.urlsplit(url).path.rsplit("/", 1)[-1]
        )
        stem = _safe_stem(filename)
        if not stem:
            continue

        label = audio.find_previous("strong")
        title = " ".join(label.get_text(" ", strip=True).split()) if label else ""
        if not title or len(title) > 120:
            title = urllib.parse.unquote(filename).rsplit(".", 1)[0]

        output_filename = f"{stem}.mpga"
        previous_url = filename_sources.get(output_filename)
        if previous_url is not None and previous_url != url:
            raise ValueError(
                "Archive contains distinct audio URLs that map to the same local "
                f"filename {output_filename!r}: {previous_url!r} and {url!r}"
            )
        filename_sources[output_filename] = url

        tracks.append(
            {
                "index": len(tracks) + 1,
                "title": title,
                "url": url,
                "filename": output_filename,
            }
        )

    return tracks


if __name__ == "__main__":
    found = fetch_tracks()
    print(f"Found {len(found)} audio tracks:")
    for track in found:
        print(
            f"[{track['index']:02d}] {track['title']} -> "
            f"{track['filename']} ({track['url']})"
        )
