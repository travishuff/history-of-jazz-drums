import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from scripts import transcriber


class FakeSegment:
    start = 0.0
    end = 1.25
    text = " Test transcription. "


class FakeWhisperModel:
    constructions = 0
    transcriptions = 0

    def __init__(self, model_name, device, compute_type):
        self.model_name = model_name
        self.device = device
        self.compute_type = compute_type
        type(self).constructions += 1

    def transcribe(self, audio_path, beam_size):
        del audio_path, beam_size
        type(self).transcriptions += 1
        return [FakeSegment()], SimpleNamespace(
            language="en", language_probability=0.99
        )


class TranscriberArtifactTests(unittest.TestCase):
    def setUp(self):
        FakeWhisperModel.constructions = 0
        FakeWhisperModel.transcriptions = 0

    def test_transcription_writes_metadata_uses_cache_and_honors_force(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            audio = root / "episode.mpga"
            transcript_dir = root / "transcripts"
            audio.write_bytes(b"audio-content")
            fake_module = SimpleNamespace(WhisperModel=FakeWhisperModel)

            with (
                patch.object(transcriber, "TRANSCRIPT_DIR", transcript_dir),
                patch.dict(sys.modules, {"faster_whisper": fake_module}),
            ):
                text_path = transcriber.transcribe_audio(audio, model_name="base")
                cached_path = transcriber.transcribe_audio(audio, model_name="base")
                forced_path = transcriber.transcribe_audio(
                    audio, model_name="base", force=True
                )

            self.assertEqual(text_path, cached_path)
            self.assertEqual(text_path, forced_path)
            self.assertEqual(FakeWhisperModel.constructions, 2)
            self.assertEqual(FakeWhisperModel.transcriptions, 2)

            json_path = transcript_dir / "episode_transcript.json"
            metadata_path = transcript_dir / "episode_transcript.meta.json"
            self.assertEqual(
                json.loads(json_path.read_text(encoding="utf-8"))[0]["text"],
                "Test transcription.",
            )
            metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
            self.assertEqual(
                metadata["schema_version"], transcriber.CACHE_SCHEMA_VERSION
            )
            self.assertEqual(metadata["model"], "base")
            self.assertEqual(metadata["source"], transcriber._source_fingerprint(audio))
            self.assertTrue(
                transcriber._cache_is_valid(
                    audio, "base", text_path, json_path, metadata_path
                )
            )

    def test_failed_artifact_promotion_restores_previous_valid_cache(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            audio = root / "episode.mpga"
            transcript_dir = root / "transcripts"
            audio.write_bytes(b"audio-content")
            fake_module = SimpleNamespace(WhisperModel=FakeWhisperModel)

            with (
                patch.object(transcriber, "TRANSCRIPT_DIR", transcript_dir),
                patch.dict(sys.modules, {"faster_whisper": fake_module}),
            ):
                text_path = transcriber.transcribe_audio(audio)
                json_path = transcript_dir / "episode_transcript.json"
                metadata_path = transcript_dir / "episode_transcript.meta.json"
                originals = {
                    path: path.read_bytes()
                    for path in (text_path, json_path, metadata_path)
                }

                real_replace = os.replace
                failed = False

                def fail_during_json_promotion(source, target):
                    nonlocal failed
                    source_path = Path(source)
                    target_path = Path(target)
                    if (
                        not failed
                        and source_path.name.endswith(".tmp")
                        and target_path == json_path
                    ):
                        failed = True
                        raise OSError("simulated promotion failure")
                    return real_replace(source, target)

                with patch.object(
                    transcriber.os, "replace", side_effect=fail_during_json_promotion
                ):
                    with self.assertRaisesRegex(OSError, "promotion failure"):
                        transcriber.transcribe_audio(audio, force=True)

            for path, content in originals.items():
                self.assertEqual(path.read_bytes(), content)
            self.assertTrue(
                transcriber._cache_is_valid(
                    audio, "base", text_path, json_path, metadata_path
                )
            )
            self.assertEqual(list(transcript_dir.glob("*.tmp")), [])
            self.assertEqual(list(transcript_dir.glob("*.bak")), [])

    def test_audio_change_during_transcription_is_rejected(self):
        class MutatingWhisperModel(FakeWhisperModel):
            def transcribe(self, audio_path, beam_size):
                Path(audio_path).write_bytes(b"changed-during-transcription")
                return super().transcribe(audio_path, beam_size)

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            audio = root / "episode.mpga"
            transcript_dir = root / "transcripts"
            audio.write_bytes(b"initial-audio")

            with (
                patch.object(transcriber, "TRANSCRIPT_DIR", transcript_dir),
                patch.dict(
                    sys.modules,
                    {
                        "faster_whisper": SimpleNamespace(
                            WhisperModel=MutatingWhisperModel
                        )
                    },
                ),
            ):
                with self.assertRaisesRegex(
                    RuntimeError, "changed during transcription"
                ):
                    transcriber.transcribe_audio(audio)

            self.assertEqual(list(transcript_dir.glob("*_transcript.*")), [])


if __name__ == "__main__":
    unittest.main()
