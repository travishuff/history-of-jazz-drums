#!/usr/bin/env python3
import sys
import argparse
from scraper import fetch_tracks
from downloader import download_track
from transcriber import transcribe_audio
from summarizer import generate_summary_from_transcript

def main():
    parser = argparse.ArgumentParser(description="History of Jazz Drums Transcriber & Summarizer")
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--first", action="store_true", help="Process only the first track.")
    selection.add_argument("--all", action="store_true", help="Process every discovered track.")
    selection.add_argument("--index", type=int, help="Process a specific one-based track index.")
    parser.add_argument("--model", type=str, default="base", help="Whisper model size (tiny, base, small, medium, large).")
    
    args = parser.parse_args()
    
    tracks = fetch_tracks()
    if not tracks:
        print("Error: No tracks found on target web page.")
        sys.exit(1)
        
    print(f"Fetched {len(tracks)} tracks from webpage.")
    
    if args.all:
        print("\n==================================================")
        print("PHASE 1: DOWNLOADING ALL AUDIO FILES")
        print("==================================================")
        downloaded_paths = []
        for track in tracks:
            audio_path = download_track(track)
            downloaded_paths.append((track, audio_path))
            
        print("\n==================================================")
        print("PHASE 2: TRANSCRIBING & SUMMARIZING EACH TRACK")
        print("==================================================")
        for track, audio_path in downloaded_paths:
            print(f"\n---> Processing Track {track['index']}/{len(tracks)}: {track['title']}")
            transcript_path = transcribe_audio(audio_path, model_name=args.model)
            summary_path = generate_summary_from_transcript(transcript_path, track["title"])
            print(f"Finished Track {track['index']}: Summary at {summary_path.name}")
            
    elif args.first:
        print("Running in SINGLE-FILE mode for Track #1...")
        track = tracks[0]
        audio_path = download_track(track)
        transcript_path = transcribe_audio(audio_path, model_name=args.model)
        summary_path = generate_summary_from_transcript(transcript_path, track["title"])
        print(f"\nFinished Track #1: {summary_path.name}")
        
    elif args.index is not None:
        idx = args.index - 1
        if 0 <= idx < len(tracks):
            track = tracks[idx]
            audio_path = download_track(track)
            transcript_path = transcribe_audio(audio_path, model_name=args.model)
            summary_path = generate_summary_from_transcript(transcript_path, track["title"])
            print(f"\nFinished Track #{args.index}: {summary_path.name}")
        else:
            parser.error(f"index must be between 1 and {len(tracks)}")

if __name__ == "__main__":
    main()
