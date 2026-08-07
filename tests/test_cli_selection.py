import sys
import tempfile
import unittest
from contextlib import ExitStack, redirect_stderr
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from scripts import main as pipeline_main


def archive_tracks():
    return [
        {
            "index": 1,
            "title": "Dodds A",
            "url": "https://example.test/1a",
            "filename": "01_Baby_Dodds_Zutty_1A.mpga",
        },
        {
            "index": 2,
            "title": "Dodds B",
            "url": "https://example.test/1b",
            "filename": "02_Baby_Dodds_Zutty_1B.mpga",
        },
        {
            "index": 3,
            "title": "Early A",
            "url": "https://example.test/2a",
            "filename": "03_Pollack_Marshall_Barbarin_King_2A.mpga",
        },
        {
            "index": 4,
            "title": "Early B",
            "url": "https://example.test/2b",
            "filename": "04_Pollack_Marshall_Barbarin_King_2B.mpga",
        },
    ]


class CliSelectionTests(unittest.TestCase):
    def test_index_processes_only_the_containing_episode(self):
        downloaded: list[str] = []
        summarized: list[str] = []

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)

            def download(track):
                downloaded.append(track["filename"])
                return root / track["filename"]

            def transcribe(audio_path, model_name, force):
                del model_name, force
                path = root / f"{audio_path.stem}_transcript.txt"
                path.write_text("transcript", encoding="utf-8")
                return path

            def summarize(profile_key, transcript_dir):
                del transcript_dir
                summarized.append(profile_key)
                return root / "summary.md"

            with ExitStack() as stack:
                stack.enter_context(
                    patch.object(
                        pipeline_main, "fetch_tracks", return_value=archive_tracks()
                    )
                )
                stack.enter_context(
                    patch.object(pipeline_main, "download_track", side_effect=download)
                )
                stack.enter_context(
                    patch.object(
                        pipeline_main, "transcribe_audio", side_effect=transcribe
                    )
                )
                stack.enter_context(
                    patch.object(
                        pipeline_main,
                        "generate_episode_summary",
                        side_effect=summarize,
                    )
                )
                stack.enter_context(
                    patch.object(sys, "argv", ["main.py", "--index", "3"])
                )
                pipeline_main.main()

        self.assertEqual(
            downloaded,
            [
                "03_Pollack_Marshall_Barbarin_King_2A.mpga",
                "04_Pollack_Marshall_Barbarin_King_2B.mpga",
            ],
        )
        self.assertEqual(summarized, ["early_drummers"])

    def test_alias_can_supply_a_clean_episode_pair(self):
        tracks = [
            {
                "index": 1,
                "title": "Alias A",
                "url": "https://example.test/alias",
                "filename": "01_Warren_Baby_Dodds_Zutty_Singleton_1A.mpga",
            },
            archive_tracks()[1],
        ]
        downloaded: list[str] = []

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)

            def download(track):
                downloaded.append(track["filename"])
                return root / track["filename"]

            def transcribe(audio_path, model_name, force):
                del model_name, force
                path = root / f"{audio_path.stem}_transcript.txt"
                path.write_text("transcript", encoding="utf-8")
                return path

            with ExitStack() as stack:
                stack.enter_context(
                    patch.object(pipeline_main, "fetch_tracks", return_value=tracks)
                )
                stack.enter_context(
                    patch.object(pipeline_main, "download_track", side_effect=download)
                )
                stack.enter_context(
                    patch.object(
                        pipeline_main, "transcribe_audio", side_effect=transcribe
                    )
                )
                stack.enter_context(
                    patch.object(
                        pipeline_main,
                        "generate_episode_summary",
                        return_value=root / "summary.md",
                    )
                )
                stack.enter_context(patch.object(sys, "argv", ["main.py", "--first"]))
                pipeline_main.main()

        self.assertEqual(
            downloaded,
            [
                "01_Warren_Baby_Dodds_Zutty_Singleton_1A.mpga",
                "02_Baby_Dodds_Zutty_1B.mpga",
            ],
        )

    def test_missing_episode_half_fails_before_processing(self):
        with ExitStack() as stack:
            stack.enter_context(
                patch.object(
                    pipeline_main, "fetch_tracks", return_value=[archive_tracks()[0]]
                )
            )
            download = stack.enter_context(
                patch.object(pipeline_main, "download_track")
            )
            stack.enter_context(patch.object(sys, "argv", ["main.py", "--first"]))
            with self.assertRaisesRegex(ValueError, "missing its Part B"):
                pipeline_main.main()

        download.assert_not_called()

    def test_unknown_track_fails_before_processing(self):
        unknown = {
            "index": 1,
            "title": "Unknown",
            "url": "https://example.test/unknown",
            "filename": "unknown.mpga",
        }
        with ExitStack() as stack:
            stack.enter_context(
                patch.object(pipeline_main, "fetch_tracks", return_value=[unknown])
            )
            download = stack.enter_context(
                patch.object(pipeline_main, "download_track")
            )
            stack.enter_context(patch.object(sys, "argv", ["main.py", "--first"]))
            with self.assertRaisesRegex(ValueError, "No curated episode mapping"):
                pipeline_main.main()

        download.assert_not_called()

    def test_invalid_index_is_rejected_before_processing(self):
        with ExitStack() as stack:
            stack.enter_context(
                patch.object(
                    pipeline_main, "fetch_tracks", return_value=archive_tracks()
                )
            )
            download = stack.enter_context(
                patch.object(pipeline_main, "download_track")
            )
            stack.enter_context(patch.object(sys, "argv", ["main.py", "--index", "99"]))
            stack.enter_context(redirect_stderr(StringIO()))
            with self.assertRaises(SystemExit) as raised:
                pipeline_main.main()

        self.assertEqual(raised.exception.code, 2)
        download.assert_not_called()


if __name__ == "__main__":
    unittest.main()
