import json
import subprocess
import sys
from pathlib import Path

import pretty_midi
import pytest

from scripts.analyze_midi import analyze_midi

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def midi_file(tmp_path):
    midi = pretty_midi.PrettyMIDI(initial_tempo=120)
    piano = pretty_midi.Instrument(program=0)

    piano.notes.append(
        pretty_midi.Note(
            velocity=80, pitch=60, start=0, end=1
        )
    )
    piano.notes.append(
        pretty_midi.Note(
            velocity=100, pitch=64, start=1, end=2
        )
    )

    midi.instruments.append(piano)
    path = tmp_path / "sample.mid"
    midi.write(str(path))
    return path


def test_note_count(midi_file):
    report = analyze_midi(midi_file)
    assert report["total_notes"] == 2


def test_duration(midi_file):
    report = analyze_midi(midi_file)
    assert report["duration_seconds"] == pytest.approx(2.0)


def test_pitch_range(midi_file):
    report = analyze_midi(midi_file)
    assert report["pitch_range"]["minimum"] == 60
    assert report["pitch_range"]["maximum"] == 64


def test_average_velocity(midi_file):
    report = analyze_midi(midi_file)
    assert report["average_velocity"] == 90


def test_instrument_detection(midi_file):
    report = analyze_midi(midi_file)
    assert report["instrument_count"] == 1
    assert "Acoustic Grand Piano" in report["instruments"]


def test_tempo(midi_file):
    report = analyze_midi(midi_file)
    assert report["tempo_bpm"] == pytest.approx(120)


def test_json_export(midi_file, tmp_path):
    output = tmp_path / "report.json"

    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts/analyze_midi.py"),
            str(midi_file),
            "--output",
            str(output),
        ],
        capture_output=True,
        text=True,
        timeout=30,
    )

    assert result.returncode == 0, result.stderr
    assert output.exists()
    report = json.loads(output.read_text())
    assert report["total_notes"] == 2


def test_missing_file(tmp_path):
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts/analyze_midi.py"),
            str(tmp_path / "missing.mid"),
        ],
        capture_output=True,
        text=True,
        timeout=30,
    )

    assert result.returncode != 0
    assert "MIDI file does not exist" in result.stderr
