#!/usr/bin/env python3
import os
import sys
import json
from pathlib import Path

# Prevent OpenMP duplicate initialization crash on macOS
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

TRANSCRIPT_DIR = Path(__file__).parent / "transcripts"

def format_timestamp(seconds: float) -> str:
    """Format seconds into HH:MM:SS format."""
    mins, secs = divmod(int(seconds), 60)
    hours, mins = divmod(mins, 60)
    if hours > 0:
        return f"{hours:02d}:{mins:02d}:{secs:02d}"
    return f"{mins:02d}:{secs:02d}"

def transcribe_audio(audio_path: Path, model_name: str = "base") -> Path:
    """Transcribe an audio file using faster-whisper."""
    TRANSCRIPT_DIR.mkdir(parents=True, exist_ok=True)
    
    stem = audio_path.stem
    txt_out = TRANSCRIPT_DIR / f"{stem}_transcript.txt"
    json_out = TRANSCRIPT_DIR / f"{stem}_transcript.json"
    
    if (
        txt_out.exists()
        and txt_out.stat().st_size > 100
        and json_out.exists()
        and json_out.stat().st_size > 2
    ):
        print(f"Skipping transcription (already exists): {txt_out.name}")
        return txt_out

    print(f"Loading faster-whisper model ('{model_name}')...")
    from faster_whisper import WhisperModel
    
    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    
    print(f"Transcribing {audio_path.name}...")
    segments, info = model.transcribe(str(audio_path), beam_size=5)
    
    print(f"Detected language '{info.language}' with probability {info.language_probability:.2f}")
    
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
        segments_json.append({
            "start": segment.start,
            "end": segment.end,
            "text": text
        })
        
    full_text = "\n".join(lines)
    txt_tmp = txt_out.with_suffix(txt_out.suffix + ".tmp")
    json_tmp = json_out.with_suffix(json_out.suffix + ".tmp")
    txt_tmp.write_text(full_text, encoding="utf-8")
    json_tmp.write_text(
        json.dumps(segments_json, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    os.replace(txt_tmp, txt_out)
    os.replace(json_tmp, json_out)
        
    print(f"Transcription saved to: {txt_out.name}")
    return txt_out

if __name__ == "__main__":
    if len(sys.argv) > 1:
        target = Path(sys.argv[1])
        transcribe_audio(target)
    else:
        print("Usage: python transcriber.py <path_to_audio_file>")
