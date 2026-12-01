"""Analyze MIDI files and export statistical reports."""

import argparse
import json
from pathlib import Path
from collections import Counter

import pretty_midi


def analyze_midi(file):
    midi = pretty_midi.PrettyMIDI(str(file))

    notes = [
        note
        for instrument in midi.instruments
        for note in instrument.notes
    ]

    duration = midi.get_end_time()
    count = len(notes)
    _, tempos = midi.get_tempo_changes()

    report = {
        "file": str(file),
        "duration_seconds": round(duration, 2),
        "total_notes": count,
        "instrument_count": len(midi.instruments),
        "instruments": [
            "Drums" if instrument.is_drum else
            pretty_midi.program_to_instrument_name(
                instrument.program
            )
            for instrument in midi.instruments
        ],
        "tempo_bpm": round(float(tempos[0]), 2),
        "tempo_changes": len(tempos),
        "notes_per_second": round(
            count / duration, 2
        ) if duration else 0,
        "average_velocity": round(
            sum(n.velocity for n in notes) / count, 2
        ) if count else 0,
        "average_note_duration": round(
            sum(n.end - n.start for n in notes) / count, 3
        ) if count else 0,
        "pitch_range": {
            "minimum": min(
                (n.pitch for n in notes), default=None
            ),
            "maximum": max(
                (n.pitch for n in notes), default=None
            ),
        },
        "pitch_distribution": dict(
            Counter(
                pretty_midi.note_number_to_name(n.pitch)
                for n in notes
            )
        ),
    }

    return report


def main():
    parser = argparse.ArgumentParser(
        description="Advanced MIDI analysis"
    )
    parser.add_argument("file", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if not args.file.is_file():
        parser.error("MIDI file does not exist")

    try:
        report = analyze_midi(args.file)
        result = json.dumps(report, indent=4)
        print(result)

        if args.output:
            args.output.parent.mkdir(
                parents=True, exist_ok=True
            )
            args.output.write_text(result, encoding="utf-8")
            print(f"Report saved to: {args.output}")

    except Exception as exc:
        parser.exit(1, f"Analysis failed: {exc}\n")


if __name__ == "__main__":
    main()
