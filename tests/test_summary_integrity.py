import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import batch_summarize
from scripts.curated_summaries import (
    EPISODES,
    PROFILES,
    STEM_TO_PROFILE,
    THEME_1,
    THEME_2,
    THEME_3,
    THEME_4,
)
from scripts.summarizer import build_episode_summary

ROOT = Path(__file__).resolve().parents[1]
CORE_THEMES = (THEME_1, THEME_2, THEME_3, THEME_4)


class CuratedDataContractTests(unittest.TestCase):
    def test_profiles_episodes_sources_and_themes_form_a_complete_contract(self):
        self.assertEqual(set(PROFILES), set(EPISODES))
        output_stems = [episode["output_stem"] for episode in EPISODES.values()]
        self.assertEqual(len(output_stems), len(set(output_stems)))

        for profile_key, episode in EPISODES.items():
            profile = PROFILES[profile_key]
            self.assertTrue(profile["title"].strip())
            self.assertTrue(profile["overview"].strip())
            self.assertEqual(set(profile["themes"]), set(CORE_THEMES))
            self.assertEqual(set(profile["parts"]), {"A", "B"})

            for theme in CORE_THEMES:
                self.assertTrue(profile["themes"][theme])
                self.assertTrue(
                    all(bullet.strip() for bullet in profile["themes"][theme])
                )
                for part in ("A", "B"):
                    self.assertIn(theme, profile["parts"][part]["themes"])
                    self.assertTrue(profile["parts"][part]["themes"][theme])

            for part in ("A", "B"):
                source_stem = episode["sources"][part]
                self.assertEqual(STEM_TO_PROFILE[source_stem], (profile_key, part))

    def test_committed_summaries_match_renderer_and_link_existing_sources(self):
        transcript_dir = ROOT / "transcripts"
        summary_dir = ROOT / "summaries"

        for profile_key, episode in EPISODES.items():
            rendered = build_episode_summary(profile_key, transcript_dir)
            output = summary_dir / f"{episode['output_stem']}_summary.md"
            self.assertEqual(output.read_text(encoding="utf-8"), rendered)

            linked_sources = re.findall(
                r"\(\.\./transcripts/([^)]+_transcript\.txt)\)", rendered
            )
            self.assertEqual(len(linked_sources), 2)
            for source in linked_sources:
                self.assertTrue(
                    (transcript_dir / source).is_file(),
                    f"Missing linked transcript: {source}",
                )


class SummaryTransactionTests(unittest.TestCase):
    def test_swap_failure_restores_original_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            summary_dir = root / "summaries"
            summary_dir.mkdir()
            existing = summary_dir / "existing.md"
            existing.write_text("original", encoding="utf-8")
            original_replace = Path.replace
            failed = False

            def fail_staging_promotion(path, target):
                nonlocal failed
                if not failed and path.name.startswith(".summaries-staging-"):
                    failed = True
                    raise OSError("simulated directory promotion failure")
                return original_replace(path, target)

            with (
                patch.object(
                    batch_summarize,
                    "_render_all",
                    return_value={"new.md": "replacement"},
                ),
                patch.object(Path, "replace", new=fail_staging_promotion),
            ):
                with self.assertRaisesRegex(OSError, "promotion failure"):
                    batch_summarize.regenerate_summaries(
                        root / "transcripts", summary_dir
                    )

            self.assertEqual(existing.read_text(encoding="utf-8"), "original")
            self.assertFalse((summary_dir / "new.md").exists())
            self.assertEqual(list(root.glob(".summaries-*")), [])

    def test_two_regenerations_are_byte_identical_and_leave_no_artifacts(self):
        transcript_dir = ROOT / "transcripts"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            summary_dir = root / "summaries"
            summary_dir.mkdir()
            (summary_dir / "notes.md").write_text("preserve", encoding="utf-8")

            batch_summarize.regenerate_summaries(transcript_dir, summary_dir)
            first = {
                path.name: path.read_bytes()
                for path in sorted(summary_dir.iterdir())
                if path.is_file()
            }
            batch_summarize.regenerate_summaries(transcript_dir, summary_dir)
            second = {
                path.name: path.read_bytes()
                for path in sorted(summary_dir.iterdir())
                if path.is_file()
            }

            self.assertEqual(first, second)
            self.assertEqual(len(list(summary_dir.glob("*_AB_summary.md"))), 16)
            self.assertEqual(list(root.glob(".summaries-*")), [])


if __name__ == "__main__":
    unittest.main()
