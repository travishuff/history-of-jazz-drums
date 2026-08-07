import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import batch_summarize, downloader, main as pipeline_main, transcriber
from scripts.curated_summaries import EPISODES
from scripts.scraper import fetch_tracks
from scripts.summarizer import build_episode_summary, build_summary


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

    @patch("urllib.request.urlopen")
    def test_distinct_urls_cannot_share_an_output_filename(self, urlopen):
        html = b"""
        <strong>First</strong><audio src="../one/shared.mp3"></audio>
        <strong>Second</strong><audio src="../two/shared.mp3"></audio>
        """
        urlopen.return_value = FakeResponse(html)

        with self.assertRaisesRegex(ValueError, "same local filename"):
            fetch_tracks("https://example.test/archive/index.html")


class DownloaderTests(unittest.TestCase):
    @patch("urllib.request.urlopen")
    def test_download_is_atomically_promoted(self, urlopen):
        payload = b"a" * downloader.MIN_AUDIO_BYTES
        urlopen.return_value = FakeResponse(payload, "audio/mpeg")
        track = {
            "index": 1,
            "title": "Test",
            "url": "https://example.test/a",
            "filename": "a.mpga",
        }

        with tempfile.TemporaryDirectory() as directory, patch.object(
            downloader, "DOWNLOAD_DIR", Path(directory)
        ):
            result = downloader.download_track(track)
            self.assertEqual(result.read_bytes(), payload)
            self.assertFalse(result.with_suffix(".mpga.part").exists())


class SummarizerTests(unittest.TestCase):
    def test_curated_summary_is_explanatory_and_has_no_timestamp_quotes(self):
        path = (
            Path(__file__).parents[1]
            / "transcripts"
            / "01_Baby_Dodds_Zutty_1A_transcript.txt"
        )
        summary = build_summary(path)

        self.assertIn("## Theme 1: Instrumental Techniques & Equipment", summary)
        self.assertIn(
            "## Theme 4: Discography & Historical Recordings Discussed", summary
        )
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

    def test_registered_source_alias_can_complete_an_episode(self):
        with tempfile.TemporaryDirectory() as directory:
            transcript_dir = Path(directory)
            alias = "01_Warren_Baby_Dodds_Zutty_Singleton_1A_transcript.txt"
            part_b = "02_Baby_Dodds_Zutty_1B_transcript.txt"
            (transcript_dir / alias).write_text("A", encoding="utf-8")
            (transcript_dir / part_b).write_text("B", encoding="utf-8")

            summary = build_episode_summary("baby_dodds_zutty", transcript_dir)

            self.assertIn(alias, summary)
            self.assertIn(part_b, summary)


class MainTests(unittest.TestCase):
    def test_all_transcriptions_finish_before_episode_summaries_start(self):
        tracks = [
            {
                "index": 1,
                "title": "Part A",
                "url": "https://example.test/a",
                "filename": "01_Baby_Dodds_Zutty_1A.mpga",
            },
            {
                "index": 2,
                "title": "Part B",
                "url": "https://example.test/b",
                "filename": "02_Baby_Dodds_Zutty_1B.mpga",
            },
        ]
        events: list[str] = []

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)

            def download(track):
                events.append(f"download:{track['index']}")
                return root / track["filename"]

            def transcribe(audio_path, model_name, force):
                del model_name, force
                events.append(f"transcribe:{audio_path.stem}")
                transcript = root / f"{audio_path.stem}_transcript.txt"
                transcript.write_text("transcript", encoding="utf-8")
                return transcript

            def summarize(profile_key, transcript_dir):
                self.assertEqual(transcript_dir, root.resolve())
                events.append(f"summarize:{profile_key}")
                return root / "summary.md"

            with (
                patch.object(pipeline_main, "fetch_tracks", return_value=tracks),
                patch.object(pipeline_main, "download_track", side_effect=download),
                patch.object(pipeline_main, "transcribe_audio", side_effect=transcribe),
                patch.object(
                    pipeline_main,
                    "generate_episode_summary",
                    side_effect=summarize,
                ),
                patch.object(sys, "argv", ["main.py", "--all"]),
            ):
                pipeline_main.main()

        self.assertEqual(
            events,
            [
                "download:1",
                "download:2",
                "transcribe:01_Baby_Dodds_Zutty_1A",
                "transcribe:02_Baby_Dodds_Zutty_1B",
                "summarize:baby_dodds_zutty",
            ],
        )

    def test_first_processes_both_halves_of_the_first_episode(self):
        tracks = [
            {
                "index": 1,
                "title": "Part A",
                "url": "https://example.test/a",
                "filename": "01_Baby_Dodds_Zutty_1A.mpga",
            },
            {
                "index": 2,
                "title": "Part B",
                "url": "https://example.test/b",
                "filename": "02_Baby_Dodds_Zutty_1B.mpga",
            },
        ]
        processed: list[str] = []

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)

            def download(track):
                processed.append(track["filename"])
                return root / track["filename"]

            def transcribe(audio_path, model_name, force):
                del model_name, force
                transcript = root / f"{audio_path.stem}_transcript.txt"
                transcript.write_text("transcript", encoding="utf-8")
                return transcript

            with (
                patch.object(pipeline_main, "fetch_tracks", return_value=tracks),
                patch.object(pipeline_main, "download_track", side_effect=download),
                patch.object(pipeline_main, "transcribe_audio", side_effect=transcribe),
                patch.object(
                    pipeline_main,
                    "generate_episode_summary",
                    return_value=root / "summary.md",
                ),
                patch.object(sys, "argv", ["main.py", "--first"]),
            ):
                pipeline_main.main()

        self.assertEqual(
            processed,
            ["01_Baby_Dodds_Zutty_1A.mpga", "02_Baby_Dodds_Zutty_1B.mpga"],
        )


class TranscriberCacheTests(unittest.TestCase):
    def test_cache_requires_matching_model_source_and_valid_json(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            audio = root / "audio.mpga"
            text = root / "audio_transcript.txt"
            segments = root / "audio_transcript.json"
            metadata = root / "audio_transcript.meta.json"
            audio.write_bytes(b"audio-v1")
            text.write_text("x" * 101, encoding="utf-8")
            segments.write_text("[]", encoding="utf-8")
            metadata.write_text(
                json.dumps(
                    {
                        "schema_version": transcriber.CACHE_SCHEMA_VERSION,
                        "model": "base",
                        "source": transcriber._source_fingerprint(audio),
                    }
                ),
                encoding="utf-8",
            )

            self.assertTrue(
                transcriber._cache_is_valid(audio, "base", text, segments, metadata)
            )
            self.assertFalse(
                transcriber._cache_is_valid(audio, "large", text, segments, metadata)
            )

            audio.write_bytes(b"audio-v2")
            self.assertFalse(
                transcriber._cache_is_valid(audio, "base", text, segments, metadata)
            )

            audio.write_bytes(b"audio-v1")
            segments.write_text("not-json", encoding="utf-8")
            self.assertFalse(
                transcriber._cache_is_valid(audio, "base", text, segments, metadata)
            )


class BatchSummarizerTests(unittest.TestCase):
    def test_preflight_failure_preserves_existing_summaries(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            summary_dir = root / "summaries"
            summary_dir.mkdir()
            existing = summary_dir / "existing.md"
            existing.write_text("keep me", encoding="utf-8")

            with patch.object(
                batch_summarize,
                "_render_all",
                side_effect=FileNotFoundError("missing transcript"),
            ):
                with self.assertRaises(FileNotFoundError):
                    batch_summarize.regenerate_summaries(
                        root / "transcripts", summary_dir
                    )

            self.assertEqual(existing.read_text(encoding="utf-8"), "keep me")

    def test_successful_swap_preserves_unmanaged_files_and_removes_legacy(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            summary_dir = root / "summaries"
            summary_dir.mkdir()
            legacy_stem = next(iter(batch_summarize.STEM_TO_PROFILE))
            legacy = summary_dir / f"{legacy_stem}_summary.md"
            unrelated = summary_dir / "notes.md"
            legacy.write_text("legacy", encoding="utf-8")
            unrelated.write_text("keep", encoding="utf-8")

            with patch.object(
                batch_summarize, "_render_all", return_value={"new.md": "new"}
            ):
                batch_summarize.regenerate_summaries(root / "transcripts", summary_dir)

            self.assertFalse(legacy.exists())
            self.assertEqual(unrelated.read_text(encoding="utf-8"), "keep")
            self.assertEqual(
                (summary_dir / "new.md").read_text(encoding="utf-8"), "new"
            )


if __name__ == "__main__":
    unittest.main()
