import json
import subprocess
import sys
import tempfile
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "generated_music" / "api"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(
    title="AI Music Generation API",
    description="AI-powered MIDI generation and analysis",
    version="1.0.0",
)


class MusicRequest(BaseModel):
    temperature: float = Field(default=0.7, gt=0, le=5)
    seed: int = Field(default=42, ge=0, le=4294967295)


def run_script(script, *args):
    try:
        subprocess.run(
            [sys.executable, str(ROOT / "scripts" / script), *args],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
            timeout=120,
        )
    except subprocess.TimeoutExpired:
        raise HTTPException(504, "Processing timed out")
    except subprocess.CalledProcessError:
        raise HTTPException(500, "Music processing failed")


@app.get("/")
def home():
    return {
        "message": "AI Music Generation API",
        "documentation": "/docs",
    }


@app.get("/health")
def health():
    if not (ROOT / "models/best_model.keras").is_file():
        raise HTTPException(503, "Model unavailable")

    return {"status": "healthy", "model_available": True}


@app.post("/generate")
def generate(request: MusicRequest):
    filename = f"{uuid4().hex}.mid"
    output = OUTPUT_DIR / filename

    run_script(
        "generate_music.py",
        "--temperature", str(request.temperature),
        "--seed", str(request.seed),
        "--output", str(output),
    )

    if not output.is_file():
        raise HTTPException(500, "MIDI generation failed")

    return {
        "status": "success",
        "filename": filename,
        "temperature": request.temperature,
        "seed": request.seed,
        "download_url": f"/download/{filename}",
    }


@app.get("/download/{filename}")
def download(filename: str):
    if Path(filename).name != filename or not filename.endswith(".mid"):
        raise HTTPException(400, "Invalid filename")

    path = OUTPUT_DIR / filename

    if not path.is_file():
        raise HTTPException(404, "MIDI file not found")

    return FileResponse(
        path,
        media_type="audio/midi",
        filename=filename,
    )


@app.post("/analyze")
def analyze(file: UploadFile = File(...)):
    if not (file.filename or "").lower().endswith((".mid", ".midi")):
        raise HTTPException(400, "Only MIDI files are supported")

    content = file.file.read(5 * 1024 * 1024 + 1)

    if len(content) > 5 * 1024 * 1024:
        raise HTTPException(413, "Maximum file size is 5 MB")

    if not content.startswith(b"MThd"):
        raise HTTPException(400, "Invalid MIDI file")

    with tempfile.TemporaryDirectory() as directory:
        source = Path(directory) / "input.mid"
        report = Path(directory) / "analysis.json"

        source.write_bytes(content)

        run_script(
            "analyze_midi.py",
            str(source),
            "--output", str(report),
        )

        result = json.loads(report.read_text())
        result["file"] = Path(file.filename or "input.mid").name
        return result
