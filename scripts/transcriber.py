#!/usr/bin/env python3
"""Transcribe archive audio with a validated, model-aware cache."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import uuid
from pathlib import Path

# Prevent OpenMP duplicate initialization crash on macOS
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

ROOT = Path(__file__).resolve().parents[1]
TRANSCRIPT_DIR = ROOT / "transcripts"
CACHE_SCHEMA_VERSION = 1


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        while chunk := file.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def _source_fingerprint(audio_path: Path) -> dict[str, str | int]:
    stat = audio_path.stat()
    return {
        "name": audio_path.name,
        "size": stat.st_size,
        "sha256": _sha256(audio_path),
    }


def _cache_is_valid(
    audio_path: Path,
    model_name: str,
    txt_out: Path,
    json_out: Path,
    metadata_out: Path,
) -> bool:
    """Return whether all cached artifacts match this audio and model."""
    if not all(path.is_file() for path in (txt_out, json_out, metadata_out)):
        return False
    if txt_out.stat().st_size == 0 or json_out.stat().st_size == 0:
        return False

    try:
        segments = json.loads(json_out.read_text(encoding="utf-8"))
        metadata = json.loads(metadata_out.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return False

    if not isinstance(segments, list) or not isinstance(metadata, dict):
        return False
    if metadata.get("schema_version") != CACHE_SCHEMA_VERSION:
        return False
    if metadata.get("model") != model_name:
        return False

    source = metadata.get("source")
    if not isinstance(source, dict):
        return False
    try:
        return source == _source_fingerprint(audio_path)
    except OSError:
        return False


def _promote_cache(replacements: list[tuple[Path, Path]]) -> None:
    """Promote cache artifacts together, restoring the old set on failure."""
    transaction_id = uuid.uuid4().hex
    backups: dict[Path, Path] = {}
    promoted: set[Path] = set()
    try:
        for _, target in replacements:
            if target.exists():
                backup = target.with_name(f".{target.name}.{transaction_id}.bak")
                os.replace(target, backup)
                backups[target] = backup
        for temporary, target in replacements:
            os.replace(temporary, target)
            promoted.add(target)
    except BaseException:
        for target in promoted:
            target.unlink(missing_ok=True)
        for target, backup in backups.items():
            if backup.exists():
                os.replace(backup, target)
        raise
    else:
        for backup in backups.values():
            backup.unlink(missing_ok=True)


def format_timestamp(seconds: float) -> str:
    """Format seconds into HH:MM:SS format."""
    mins, secs = divmod(int(seconds), 60)
    hours, mins = divmod(mins, 60)
    if hours > 0:
        return f"{hours:02d}:{mins:02d}:{secs:02d}"
    return f"{mins:02d}:{secs:02d}"


def transcribe_audio(
    audio_path: Path, model_name: str = "base", force: bool = False
) -> Path:
    """Transcribe an audio file using faster-whisper."""
    audio_path = Path(audio_path).resolve()
    if not audio_path.is_file():
        raise FileNotFoundError(f"Audio file does not exist: {audio_path}")

    TRANSCRIPT_DIR.mkdir(parents=True, exist_ok=True)

    stem = audio_path.stem
    txt_out = TRANSCRIPT_DIR / f"{stem}_transcript.txt"
    json_out = TRANSCRIPT_DIR / f"{stem}_transcript.json"
    metadata_out = TRANSCRIPT_DIR / f"{stem}_transcript.meta.json"

    if not force and _cache_is_valid(
        audio_path, model_name, txt_out, json_out, metadata_out
    ):
        print(f"Skipping transcription (already exists): {txt_out.name}")
        return txt_out

    source_fingerprint = _source_fingerprint(audio_path)

    print(f"Loading faster-whisper model ('{model_name}')...")
    from faster_whisper import WhisperModel

    model = WhisperModel(model_name, device="cpu", compute_type="int8")

    print(f"Transcribing {audio_path.name}...")
    segments, info = model.transcribe(str(audio_path), beam_size=5)

    print(
        f"Detected language '{info.language}' with probability {info.language_probability:.2f}"
    )

    lines = []
    lines.append(f"TRANSCRIPTION: {audio_path.stem}")
    lines.append("=" * 60 + "\n")

    segments_json = []
    for segment in segments:
        start_str = format_timestamp(segment.start)
        end_str = format_timestamp(segment.end)
        text = segment.text.strip()
        line_str = f"[{start_str} - {end_str}] {text}"

        # Live print progress
        print(line_str, flush=True)

        lines.append(line_str)
        segments_json.append({"start": segment.start, "end": segment.end, "text": text})

    full_text = "\n".join(lines)
    if _source_fingerprint(audio_path) != source_fingerprint:
        raise RuntimeError(f"Audio file changed during transcription: {audio_path}")

    txt_tmp = txt_out.with_suffix(txt_out.suffix + ".tmp")
    json_tmp = json_out.with_suffix(json_out.suffix + ".tmp")
    metadata_tmp = metadata_out.with_suffix(metadata_out.suffix + ".tmp")
    metadata = {
        "schema_version": CACHE_SCHEMA_VERSION,
        "model": model_name,
        "source": source_fingerprint,
        "language": info.language,
        "language_probability": info.language_probability,
    }
    try:
        txt_tmp.write_text(full_text, encoding="utf-8")
        json_tmp.write_text(
            json.dumps(segments_json, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        metadata_tmp.write_text(
            json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        _promote_cache(
            [
                (txt_tmp, txt_out),
                (json_tmp, json_out),
                (metadata_tmp, metadata_out),
            ]
        )
    finally:
        for temporary in (txt_tmp, json_tmp, metadata_tmp):
            temporary.unlink(missing_ok=True)

    print(f"Transcription saved to: {txt_out.name}")
    return txt_out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audio", type=Path, help="Audio file to transcribe")
    parser.add_argument("--model", default="base", help="faster-whisper model name")
    parser.add_argument("--force", action="store_true", help="Ignore a valid cache")
    arguments = parser.parse_args()
    transcribe_audio(arguments.audio, model_name=arguments.model, force=arguments.force)
