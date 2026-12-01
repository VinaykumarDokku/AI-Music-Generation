import os
import requests
import streamlit as st

import io
import pretty_midi
import plotly.graph_objects as go


def show_music_analytics(midi_data):
    import io
    import pretty_midi
    import pandas as pd
    import plotly.express as px

    st.subheader("Music Analytics Dashboard")

    try:
        midi = pretty_midi.PrettyMIDI(io.BytesIO(midi_data))

        notes = [
            note
            for instrument in midi.instruments
            for note in instrument.notes
        ]

        if not notes:
            st.info("No MIDI notes available.")
            return

        df = pd.DataFrame({
            "Pitch": [n.pitch for n in notes],
            "Velocity": [n.velocity for n in notes],
            "Duration": [n.end - n.start for n in notes]
        })

        try:
            tempo = f"{midi.estimate_tempo():.1f} BPM"
        except ValueError:
            tempo = "Unavailable"

        c1, c2, c3 = st.columns(3)
        c1.metric("Total Notes", len(notes))
        c2.metric("Duration", f"{midi.get_end_time():.1f} sec")
        c3.metric("Estimated Tempo", tempo)

        c4, c5, c6 = st.columns(3)
        c4.metric("Instruments", len(midi.instruments))
        c5.metric("Average Velocity", f"{df['Velocity'].mean():.1f}")
        c6.metric("Avg Note Duration", f"{df['Duration'].mean():.2f} sec")

        fig = px.histogram(
            df, x="Pitch", nbins=30,
            title="Note Pitch Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)

        fig = px.histogram(
            df, x="Velocity", nbins=20,
            title="Velocity Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)

        instruments = pd.DataFrame([
            {
                "Instrument": (
                    "Drums" if i.is_drum else
                    pretty_midi.program_to_instrument_name(i.program)
                ),
                "Notes": len(i.notes)
            }
            for i in midi.instruments
        ])

        st.subheader("Instrument Statistics")
        st.dataframe(instruments, use_container_width=True)

    except Exception as exc:
        st.warning(f"Analytics unavailable: {exc}")


def show_piano_roll(midi_data):
    st.subheader("Interactive Piano Roll")

    try:
        midi = pretty_midi.PrettyMIDI(io.BytesIO(midi_data))

        fig = go.Figure()

        for instrument in midi.instruments:
            notes = instrument.notes

            if not notes:
                continue

            fig.add_trace(go.Bar(
                x=[n.end - n.start for n in notes],
                y=[n.pitch for n in notes],
                base=[n.start for n in notes],
                orientation="h",
                width=0.8,
                name=instrument.name or
                     pretty_midi.program_to_instrument_name(
                         instrument.program
                     ),
                customdata=[
                    [pretty_midi.note_number_to_name(n.pitch),
                     n.velocity, n.start, n.end - n.start]
                    for n in notes
                ],
                hovertemplate=(
                    "Note: %{customdata[0]}<br>"
                    "Velocity: %{customdata[1]}<br>"
                    "Start: %{customdata[2]:.2f}s<br>"
                    "Duration: %{customdata[3]:.2f}s"
                    "<extra></extra>"
                )
            ))

        if not fig.data:
            st.info("No musical notes found.")
            return

        fig.update_layout(
            xaxis_title="Time (seconds)",
            yaxis_title="MIDI Note Pitch",
            template="plotly_dark",
            barmode="overlay",
            height=450,
            dragmode="zoom"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    except Exception as exc:
        st.warning(f"Piano roll unavailable: {exc}")



API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

st.set_page_config(
    page_title="AI Music Studio",
    page_icon="🎵",
    layout="wide"
)

st.title("🎵 AI Music Generation Studio")
st.caption("Deep Learning | TensorFlow | FastAPI | MIDI")

with st.sidebar:
    st.header("System Status")

    try:
        response = requests.get(
            f"{API_URL}/health", timeout=5
        )
        response.raise_for_status()
        health = response.json()

        if health.get("status") == "healthy":
            st.success("Backend Connected")
        else:
            st.warning("Backend Unhealthy")

        if health.get("model_available"):
            st.success("AI Model Available")
        else:
            st.warning("Model Unavailable")

    except requests.RequestException:
        st.error("Backend Offline")

    st.divider()
    st.header("About")
    st.write(
        "Generate and analyze MIDI music using "
        "a trained deep learning model."
    )

generate_tab, analyze_tab = st.tabs([
    "🎹 Generate Music",
    "📊 Analyze MIDI"
])

with generate_tab:
    st.header("Generate AI Music")

    temperature = st.slider(
        "Creativity (Temperature)",
        min_value=0.1,
        max_value=2.0,
        value=0.7,
        step=0.1
    )

    seed = st.number_input(
        "Random Seed",
        min_value=0,
        max_value=2147483647,
        value=42
    )

    st.caption(
        "Lower temperature produces more predictable music. "
        "Higher temperature increases variation."
    )

    if st.button("Generate Music", type="primary"):
        st.session_state.pop("generated", None)

        with st.spinner("Generating your music..."):
            try:
                response = requests.post(
                    f"{API_URL}/generate",
                    json={
                        "temperature": temperature,
                        "seed": int(seed)
                    },
                    timeout=300
                )
                response.raise_for_status()
                result = response.json()

                midi = requests.get(
                    f"{API_URL}{result['download_url']}",
                    timeout=60
                )
                midi.raise_for_status()

                st.session_state["generated"] = {
                    "result": result,
                    "data": midi.content
                }

            except (requests.RequestException, ValueError, KeyError) as exc:
                st.error(f"Generation failed: {exc}")

    if "generated" in st.session_state:
        generated = st.session_state["generated"]
        result = generated["result"]

        st.success("Music generated successfully!")

        col1, col2 = st.columns(2)
        col1.metric("Temperature", result["temperature"])
        col2.metric("Seed", result["seed"])

        show_piano_roll(generated["data"])
        show_music_analytics(generated["data"])

        st.download_button(
            "Download MIDI File",
            data=generated["data"],
            file_name=result["filename"],
            mime="audio/midi"
        )


        st.subheader("Audio Preview")

        import subprocess
        import tempfile
        import os
        from pathlib import Path

        soundfont = Path(os.environ.get(
            "SOUNDFONT_PATH",
            str(Path.home() / "soundfonts/VintageDreamsWaves.sf2")
        ))

        if not soundfont.is_file():
            st.warning("SoundFont file not found.")
        else:
            try:
                if "wav_data" not in generated:
                    with tempfile.TemporaryDirectory() as tmp:
                        midi_path = Path(tmp) / "music.mid"
                        wav_path = Path(tmp) / "music.wav"

                        midi_path.write_bytes(generated["data"])

                        subprocess.run(
                            [
                                "fluidsynth", "-ni",
                                "-F", str(wav_path),
                                "-r", "44100",
                                str(soundfont),
                                str(midi_path)
                            ],
                            check=True,
                            capture_output=True,
                            timeout=120
                        )

                        generated["wav_data"] = wav_path.read_bytes()

                st.audio(
                    generated["wav_data"],
                    format="audio/wav"
                )

                st.download_button(
                    "Download WAV File",
                    data=generated["wav_data"],
                    file_name=result["filename"].rsplit(".", 1)[0] + ".wav",
                    mime="audio/wav"
                )

            except (OSError, subprocess.SubprocessError) as exc:
                st.warning(f"Audio conversion failed: {exc}")


with analyze_tab:
    st.header("MIDI Music Analysis")

    uploaded = st.file_uploader(
        "Upload a MIDI file",
        type=["mid", "midi"]
    )

    if uploaded is not None:
        if uploaded.size > 5 * 1024 * 1024:
            st.error("Maximum file size is 5 MB.")

        elif st.button("Analyze Music", type="primary"):
            with st.spinner("Analyzing MIDI file..."):
                try:
                    response = requests.post(
                        f"{API_URL}/analyze",
                        files={
                            "file": (
                                uploaded.name,
                                uploaded.getvalue(),
                                "audio/midi"
                            )
                        },
                        timeout=120
                    )
                    response.raise_for_status()

                    st.success("Analysis completed!")
                    st.json(response.json())

                except (requests.RequestException, ValueError) as exc:
                    st.error(f"Analysis failed: {exc}")

st.divider()
st.caption("Developed by Vinay Kumar Dokku")
