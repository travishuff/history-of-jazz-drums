#!/usr/bin/env python3
"""Reliable, resumable-by-retry downloads for archive tracks."""

from __future__ import annotations

import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from .scraper import Track

ROOT = Path(__file__).resolve().parents[1]
DOWNLOAD_DIR = ROOT / "downloads"
MIN_AUDIO_BYTES = 100_000


def download_track(track: Track, force: bool = False, max_retries: int = 5) -> Path:
    """Download one track atomically, retrying transient network failures."""
    if max_retries < 1:
        raise ValueError("max_retries must be at least 1")

    DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)
    out_path = DOWNLOAD_DIR / track["filename"]
    part_path = out_path.with_suffix(out_path.suffix + ".part")

    if out_path.exists() and out_path.stat().st_size >= MIN_AUDIO_BYTES and not force:
        size_mb = out_path.stat().st_size / (1024 * 1024)
        print(f"Skipping download (already exists): {out_path.name} ({size_mb:.1f} MB)")
        return out_path

    request = urllib.request.Request(
        track["url"],
        headers={
            "User-Agent": "history-of-jazz-drums/1.0 (+educational archive tool)",
            "Referer": "https://media.music.txst.edu/schoenberg/historyofdrums.html",
        },
    )

    for attempt in range(1, max_retries + 1):
        print(
            f"Downloading [{track['index']:02d}] {track['title']} (attempt {attempt})..."
        )
        try:
            part_path.unlink(missing_ok=True)
            with urllib.request.urlopen(
                request, timeout=60
            ) as response, part_path.open("wb") as file:
                content_type = (
                    response.headers.get("Content-Type", "").partition(";")[0].lower()
                )
                if content_type.startswith("text/") or content_type in {
                    "application/json",
                    "application/xml",
                }:
                    raise OSError(
                        f"server returned non-audio content type {content_type!r}"
                    )
                try:
                    expected = int(response.headers.get("Content-Length", 0))
                except (TypeError, ValueError):
                    expected = 0
                downloaded = 0
                while chunk := response.read(256 * 1024):
                    file.write(chunk)
                    downloaded += len(chunk)
                    if expected:
                        percent = downloaded / expected * 100
                        sys.stdout.write(
                            f"\rProgress: {downloaded / 1048576:.1f}/"
                            f"{expected / 1048576:.1f} MB ({percent:.1f}%)"
                        )
                        sys.stdout.flush()

            if expected and downloaded != expected:
                raise OSError(
                    f"incomplete download: expected {expected} bytes, received {downloaded}"
                )
            if downloaded < MIN_AUDIO_BYTES:
                raise OSError(f"download is unexpectedly small ({downloaded} bytes)")

            os.replace(part_path, out_path)
            print(f"\nFinished: {out_path.name}")
            return out_path
        except (OSError, urllib.error.HTTPError, urllib.error.URLError) as error:
            part_path.unlink(missing_ok=True)
            if attempt == max_retries:
                raise RuntimeError(
                    f"Failed to download track {track['index']} after {max_retries} attempts"
                ) from error
            wait_seconds = attempt * 3
            print(f"\nDownload failed: {error}. Retrying in {wait_seconds} seconds...")
            time.sleep(wait_seconds)

    raise AssertionError("retry loop ended unexpectedly")


if __name__ == "__main__":
    from .scraper import fetch_tracks

    tracks = fetch_tracks()
    if tracks:
        download_track(tracks[0])
