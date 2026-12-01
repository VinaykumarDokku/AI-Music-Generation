# 🎵 AI Music Generation Studio

![Python](https://img.shields.io/badge/Python-3.11-blue)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Deep%20Learning-orange)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-red)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue)
![Tests](https://img.shields.io/badge/Tests-16%20Passed-brightgreen)
![CI](https://github.com/VinaykumarDokku/AI-Music-Generation/actions/workflows/ci.yml/badge.svg)

## 📌 Project Overview

AI Music Generation Studio is an end-to-end AI-powered
application that generates, analyzes, visualizes, and plays
music using deep learning.

The enhanced application integrates a trained TensorFlow/Keras
model with a FastAPI backend, an interactive Streamlit frontend,
music analytics, audio conversion, automated testing, and
Docker-based deployment.

Developed and maintained by **Vinay Kumar Dokku**.

## 🚀 Key Features

### Artificial Intelligence & Machine Learning

- TensorFlow and Keras model integration
- AI-powered music sequence generation
- Adjustable creativity temperature
- Random seed configuration
- Trained model availability monitoring
- MIDI-based music generation

### Backend Development

- RESTful APIs using FastAPI
- Music generation endpoint
- MIDI analysis endpoint
- Generated music download functionality
- Backend health monitoring
- AI model availability checks
- Interactive Swagger API documentation

### Frontend Development

- Interactive Streamlit dashboard
- Music generation controls
- Backend connection status
- AI model availability indicators
- Generate Music and Analyze MIDI interfaces
- Browser-based audio playback
- MIDI and WAV download options

### Music Processing

- MIDI file generation
- MIDI file analysis using Pretty MIDI
- WAV audio conversion using FluidSynth
- SoundFont integration
- Audio playback and export
- Music metadata extraction

### Interactive Data Visualization

- Interactive piano roll using Plotly
- Pitch distribution visualization
- Velocity distribution visualization
- Music duration analysis
- Estimated tempo calculation
- Instrument count
- Total note count
- Average note velocity
- Average note duration

### Testing & Quality Assurance

- Automated testing using Pytest
- MIDI processing validation
- API functionality testing
- Backend health check validation
- 16 automated tests successfully passed
- GitHub Actions continuous integration

### DevOps & Containerization

- Dockerized FastAPI backend
- Dockerized Streamlit frontend
- Multi-container Docker Compose architecture
- Internal container networking
- Environment-based API configuration
- Persistent generated music storage
- Automated GitHub Actions test workflows

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Frontend]
    B --> C[FastAPI REST API]
    C --> D[TensorFlow and Keras Model]
    D --> E[MIDI Generation]
    E --> F[Music Analysis]
    E --> G[FluidSynth Audio Conversion]
    F --> H[Plotly Visualizations]
    G --> I[WAV Audio]
    H --> B
    I --> B
    B --> J[MIDI and WAV Downloads]
```

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python 3.11 |
| Artificial Intelligence | TensorFlow, Keras |
| Deep Learning | Neural Networks |
| Backend Framework | FastAPI |
| Application Server | Uvicorn |
| Frontend Framework | Streamlit |
| API Communication | Requests |
| Music Processing | Pretty MIDI |
| Audio Conversion | FluidSynth |
| Data Processing | NumPy, Pandas |
| Data Visualization | Plotly |
| Automated Testing | Pytest |
| Containerization | Docker |
| Container Orchestration | Docker Compose |
| Continuous Integration | GitHub Actions |
| Version Control | Git, GitHub |

## ⚙️ Installation & Setup

### Prerequisites

- Git
- Docker Desktop
- Docker Compose

### Clone the repository

```bash
git clone https://github.com/VinaykumarDokku/AI-Music-Generation.git
cd AI-Music-Generation
```

### Build and start the application

```bash
docker compose up --build -d
```

### Verify running containers

```bash
docker compose ps
```

### Access the application

| Application | URL |
|---|---|
| Streamlit Music Studio | http://localhost:8501 |
| FastAPI Swagger Documentation | http://localhost:8000/docs |
| Backend Health Check | http://localhost:8000/health |

### Stop the application

```bash
docker compose down
```

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Check backend and model availability |
| POST | /generate | Generate AI-powered music |
| POST | /analyze | Analyze MIDI music files |
| GET | /docs | Interactive Swagger documentation |

### Backend Health Check

```bash
curl http://localhost:8000/health
```

Example response:

```json
{
  "status": "healthy",
  "model_available": true
}
```

## 🎹 How the Application Works

1. Open the Streamlit Music Studio.
2. Verify backend connectivity and model availability.
3. Configure creativity temperature and random seed.
4. Generate music using the trained AI model.
5. Visualize generated notes using the interactive piano roll.
6. Explore music analytics and statistical insights.
7. Listen to generated audio directly in the browser.
8. Download the generated MIDI or WAV file.
9. Upload MIDI files for additional analysis.

## 📊 Music Analytics Dashboard

The application provides interactive music analysis,
including:

- Total notes
- Music duration
- Estimated tempo in BPM
- Number of instruments
- Average note velocity
- Average note duration
- Pitch distribution
- Velocity distribution
- Interactive piano roll

## 📂 Project Structure

Key application files and directories:

```text
AI-Music-Generation/
├── frontend/
│   └── app.py
├── tests/
├── generated_music/
├── .github/
│   └── workflows/
├── Dockerfile
├── Dockerfile.frontend
├── docker-compose.yml
├── .dockerignore
├── requirements.txt
├── requirements-api.txt
├── requirements-analysis.txt
├── requirements-frontend.txt
└── README.md
```

## 🧪 Automated Testing

Run the automated test suite from a Python environment
with the project dependencies installed:

```bash
python -m pytest tests/ -v
```

### Verified Local Test Results

| Metric | Result |
|---|---|
| Total Tests | 16 |
| Passed | 16 |
| Failed | 0 |
| Pass Rate | 100% |

## 🔄 Continuous Integration

GitHub Actions automatically executes the project's
configured test workflow to validate repository changes.

[View GitHub Actions](https://github.com/VinaykumarDokku/AI-Music-Generation/actions)

## 🐳 Docker Deployment

The application uses a multi-container architecture.

| Container | Technology | Port |
|---|---|---|
| ai-music-api | FastAPI | 8000 |
| ai-music-frontend | Streamlit | 8501 |

The frontend communicates with the backend through
the internal Docker Compose network.

Generated music files are stored using a mounted volume.

## 💡 Engineering Contributions

- Integrated a trained deep learning model with REST APIs.
- Built an interactive music generation web application.
- Implemented MIDI generation and analysis workflows.
- Integrated WAV conversion and browser-based audio playback.
- Developed interactive music analytics dashboards.
- Implemented configurable music generation parameters.
- Added automated testing and continuous integration.
- Containerized frontend and backend services.
- Configured multi-container networking and deployment.
- Validated end-to-end application functionality.

## 🌟 Future Enhancements

- Transformer-based music generation
- Advanced music style customization
- User authentication
- Music generation history
- Cloud deployment
- Additional audio export formats

## 👨‍💻 Developer & Maintainer

### Vinay Kumar Dokku

AI/ML Engineer | Full-Stack Developer | Software Engineer

Research Interests:
Artificial Intelligence, Machine Learning, Deep Learning,
Full-Stack Development, and Cloud Computing.

- GitHub: https://github.com/VinaykumarDokku
- Portfolio: https://vinaykumardokku.github.io/

## 📄 Project Credits

See [CREDITS.md](CREDITS.md) for original project attribution.

