import json
import sys
import tempfile
import unittest
import urllib.request
from contextlib import ExitStack
from email.message import Message
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import downloader
import main as pipeline_main
import scraper
import summarizer
import transcriber


class FakeResponse:
    def __init__(self, body: bytes, content_type: str):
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


class FakeSegment:
    start = 0.0
    end = 1.0
    text = " Mel Lewis discusses the drummer. "


class FakeWhisperModel:
    constructions = 0

    def __init__(self, model_name, device, compute_type):
        del model_name, device, compute_type
        type(self).constructions += 1

    def transcribe(self, audio_path, beam_size):
        del audio_path, beam_size
        return [FakeSegment()], SimpleNamespace(
            language="en", language_probability=0.98
        )


class HermeticPipelineTests(unittest.TestCase):
    def test_fake_archive_runs_end_to_end_and_reuses_its_cache(self):
        html = b"""
        <strong>Baby Dodds and Zutty Singleton, Part A</strong>
        <audio src="audio/01_Baby_Dodds_Zutty_1A.mp3"></audio>
        <strong>Baby Dodds and Zutty Singleton, Part B</strong>
        <audio src="audio/02_Baby_Dodds_Zutty_1B.mp3"></audio>
        """
        audio_payloads = {
            "https://example.test/archive/audio/01_Baby_Dodds_Zutty_1A.mp3": b"a"
            * downloader.MIN_AUDIO_BYTES,
            "https://example.test/archive/audio/02_Baby_Dodds_Zutty_1B.mp3": b"b"
            * downloader.MIN_AUDIO_BYTES,
        }

        def urlopen(request, timeout):
            del timeout
            url = (
                request.full_url
                if isinstance(request, urllib.request.Request)
                else request
            )
            if url == "https://example.test/archive/index.html":
                return FakeResponse(html, "text/html; charset=utf-8")
            return FakeResponse(audio_payloads[url], "audio/mpeg")

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            download_dir = root / "downloads"
            transcript_dir = root / "transcripts"
            summary_dir = root / "summaries"
            FakeWhisperModel.constructions = 0

            with ExitStack() as stack:
                stack.enter_context(
                    patch.object(
                        scraper,
                        "PAGE_URL",
                        "https://example.test/archive/index.html",
                    )
                )
                stack.enter_context(
                    patch.object(
                        pipeline_main,
                        "fetch_tracks",
                        side_effect=lambda: scraper.fetch_tracks(
                            "https://example.test/archive/index.html"
                        ),
                    )
                )
                stack.enter_context(
                    patch.object(downloader, "DOWNLOAD_DIR", download_dir)
                )
                stack.enter_context(
                    patch.object(transcriber, "TRANSCRIPT_DIR", transcript_dir)
                )
                stack.enter_context(
                    patch.object(summarizer, "SUMMARY_DIR", summary_dir)
                )
                mocked_urlopen = stack.enter_context(
                    patch("urllib.request.urlopen", side_effect=urlopen)
                )
                stack.enter_context(
                    patch.dict(
                        sys.modules,
                        {
                            "faster_whisper": SimpleNamespace(
                                WhisperModel=FakeWhisperModel
                            )
                        },
                    )
                )
                stack.enter_context(patch.object(sys, "argv", ["main.py", "--all"]))
                pipeline_main.main()
                first_summary = (
                    summary_dir / "01_Baby_Dodds_Zutty_Singleton_AB_summary.md"
                ).read_bytes()
                pipeline_main.main()

            self.assertEqual(len(list(download_dir.glob("*.mpga"))), 2)
            self.assertEqual(len(list(transcript_dir.glob("*_transcript.txt"))), 2)
            self.assertEqual(len(list(transcript_dir.glob("*_transcript.json"))), 2)
            self.assertEqual(
                len(list(transcript_dir.glob("*_transcript.meta.json"))), 2
            )
            self.assertEqual(len(list(summary_dir.glob("*_AB_summary.md"))), 1)
            self.assertEqual(FakeWhisperModel.constructions, 2)
            self.assertEqual(mocked_urlopen.call_count, 4)

            summary_path = summary_dir / "01_Baby_Dodds_Zutty_Singleton_AB_summary.md"
            self.assertEqual(summary_path.read_bytes(), first_summary)
            summary = summary_path.read_text(encoding="utf-8")
            self.assertIn("01_Baby_Dodds_Zutty_1A_transcript.txt", summary)
            self.assertIn("02_Baby_Dodds_Zutty_1B_transcript.txt", summary)

            for metadata_path in transcript_dir.glob("*_transcript.meta.json"):
                metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
                self.assertEqual(metadata["model"], "base")
                self.assertEqual(len(metadata["source"]["sha256"]), 64)


if __name__ == "__main__":
    unittest.main()
