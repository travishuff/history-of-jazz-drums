import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import downloader
from curated_summaries import EPISODES
from scraper import fetch_tracks
from summarizer import build_summary


class FakeResponse:
    def __init__(self, body: bytes, content_type: str = "text/html; charset=utf-8"):
        from email.message import Message

        self.body = body
        self.headers = Message()
        self.headers["Content-Type"] = content_type
        self.headers["Content-Length"] = str(len(body))

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self, size: int = -1):
        if size == -1:
            body, self.body = self.body, b""
            return body
        body, self.body = self.body[:size], self.body[size:]
        return body


class ScraperTests(unittest.TestCase):
    @patch("urllib.request.urlopen")
    def test_relative_urls_and_duplicate_audio_are_handled(self, urlopen):
        html = b"""
        <strong>01 Warren &quot;Baby&quot; Dodds</strong>
        <audio><source src="../audio/01%20Baby.mp3"></audio>
        <audio><source src="../audio/01%20Baby.mp3"></audio>
        """
        urlopen.return_value = FakeResponse(html)

        tracks = fetch_tracks("https://example.test/archive/index.html")

        self.assertEqual(len(tracks), 1)
        self.assertEqual(tracks[0]["url"], "https://example.test/audio/01%20Baby.mp3")
        self.assertEqual(tracks[0]["filename"], "01_Baby.mpga")


class DownloaderTests(unittest.TestCase):
    @patch("urllib.request.urlopen")
    def test_download_is_atomically_promoted(self, urlopen):
        payload = b"a" * downloader.MIN_AUDIO_BYTES
        urlopen.return_value = FakeResponse(payload, "audio/mpeg")
        track = {"index": 1, "title": "Test", "url": "https://example.test/a", "filename": "a.mpga"}

        with tempfile.TemporaryDirectory() as directory, patch.object(
            downloader, "DOWNLOAD_DIR", Path(directory)
        ):
            result = downloader.download_track(track)
            self.assertEqual(result.read_bytes(), payload)
            self.assertFalse(result.with_suffix(".mpga.part").exists())


class SummarizerTests(unittest.TestCase):
    def test_curated_summary_is_explanatory_and_has_no_timestamp_quotes(self):
        path = Path(__file__).parents[1] / "transcripts" / "01_Baby_Dodds_Zutty_1A_transcript.txt"
        summary = build_summary(path)

        self.assertIn("## Theme 1: Instrumental Techniques & Equipment", summary)
        self.assertIn("## Theme 4: Discography & Historical Recordings Discussed", summary)
        self.assertIn("wooden snare and bass-drum rims", summary)
        self.assertIn("02_Baby_Dodds_Zutty_1B_transcript.txt", summary)
        self.assertIn("Parts A & B Combined", summary)
        self.assertIn("- Baby Dodds's unaccompanied solos", summary)
        self.assertNotRegex(summary, r"\*\*\[\d{1,2}:\d{2}")

    def test_episode_filenames_are_unique_and_marked_combined(self):
        output_stems = [episode["output_stem"] for episode in EPISODES.values()]
        self.assertEqual(len(output_stems), 16)
        self.assertEqual(len(set(output_stems)), 16)
        self.assertTrue(all(stem.endswith("_AB") for stem in output_stems))

    def test_unknown_transcript_requires_curated_content(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "unknown_transcript.txt"
            path.write_text("[00:00 - 00:01] text", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "No curated explanatory summary"):
                build_summary(path)


if __name__ == "__main__":
    unittest.main()
