from fastapi.testclient import TestClient
from api.main import app
import io
import pretty_midi

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_download_missing_file():
    response = client.get("/download/nonexistent.mid")
    assert response.status_code == 404


def test_analyze_valid_midi():
    midi = pretty_midi.PrettyMIDI()
    piano = pretty_midi.Instrument(program=0)
    piano.notes.append(
        pretty_midi.Note(
            velocity=90,
            pitch=60,
            start=0,
            end=1
        )
    )
    midi.instruments.append(piano)

    buffer = io.BytesIO()
    midi.write(buffer)

    response = client.post(
        "/analyze",
        files={
            "file": (
                "test.mid",
                buffer.getvalue(),
                "audio/midi"
            )
        }
    )

    assert response.status_code == 200
    data = response.json()
    assert data["total_notes"] == 1
    assert data["instrument_count"] == 1
    assert data["file"] == "test.mid"
