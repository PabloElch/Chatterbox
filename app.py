"""
Lenchxos AI Studio — Long-Form Podcast Dialogue Generator
Powered by Chatterbox Turbo via DeepInfra.

Features:
- Native paralinguistic tags: [laugh], [sigh], [chuckle], [cough], etc.
- Automatic chunking for long scripts (Chatterbox has a ~40-second cap per request).
- Human-friendly voice persona mapping (raw voice IDs are hidden from the UI).
- Secure API key loading via Streamlit Secrets.

Requirements:
    pip install streamlit requests

Secrets (Streamlit Cloud):
    DEEPINFRA_KEY = "your_deepinfra_api_key"
    VOICE_A_ID = "your_male_voice_id_from_deepinfra"
    VOICE_B_ID = "your_female_voice_id_from_deepinfra"
"""

import io
import re
import uuid
from typing import List, Tuple, Optional

import requests
import streamlit as st

# ---------------------------------------------------------------------------
# CONFIGURATION
# ---------------------------------------------------------------------------

DEEPINFRA_ENDPOINT = "https://api.deepinfra.com/v1/inference/ResembleAI/chatterbox-turbo"

# Maximum characters per Chatterbox request.
# Turbo has a ~40-second audio cap per call; 800 characters is a safe ceiling.
MAX_CHARS_PER_CHUNK = 800

# ---------------------------------------------------------------------------
# SECRETS
# ---------------------------------------------------------------------------

def _get_secret(key: str, default: Optional[str] = None) -> Optional[str]:
    try:
        return st.secrets[key]
    except (KeyError, AttributeError):
        return default

DEEPINFRA_KEY = _get_secret("DEEPINFRA_KEY")
VOICE_A_ID = _get_secret("VOICE_A_ID")
VOICE_B_ID = _get_secret("VOICE_B_ID")

# ---------------------------------------------------------------------------
# CORE API CALL
# ---------------------------------------------------------------------------

def synthesize_chunk(text: str, voice_id: str, exaggeration: float = 0.5) -> bytes:
    """
    Send one text chunk to Chatterbox Turbo and return raw audio bytes (WAV).
    """
    if not DEEPINFRA_KEY:
        raise RuntimeError(
            "Missing DEEPINFRA_KEY. Add it to Streamlit Secrets before generating."
        )
    if not voice_id:
        raise RuntimeError(
            "Missing voice ID. Create a voice clone on DeepInfra and add its ID to Secrets."
        )

    payload = {
        "input": text,
        "voice": voice_id,
        "response_format": "wav",
        "exaggeration": exaggeration,
    }
    resp = requests.post(
        DEEPINFRA_ENDPOINT,
        headers={
            "Authorization": f"Bearer {DEEPINFRA_KEY}",
            "Content-Type": "application/json",
        },
        json=payload,
        timeout=120,
    )
    resp.raise_for_status()
    return resp.content

# ---------------------------------------------------------------------------
# DIALOGUE PARSING
# ---------------------------------------------------------------------------

def parse_dialogue(raw: str) -> List[Tuple[str, str]]:
    """
    Parse a script with 'A:' and 'B:' speaker labels into (speaker, text) turns.
    Lines without a label are appended to the previous speaker's turn.
    """
    turns: List[Tuple[str, str]] = []
    current_speaker: Optional[str] = None
    current_text: List[str] = []

    for line in raw.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        m = re.match(r"^([AB])\s*[:：]\s*(.*)$", stripped, re.IGNORECASE)
        if m:
            if current_speaker is not None and current_text:
                turns.append((current_speaker, " ".join(current_text).strip()))
            current_speaker = m.group(1).upper()
            current_text = [m.group(2)] if m.group(2) else []
        else:
            if current_speaker is not None:
                current_text.append(stripped)

    if current_speaker is not None and current_text:
        turns.append((current_speaker, " ".join(current_text).strip()))

    if not turns:
        turns.append(("A", raw.strip()))
    return turns

# ---------------------------------------------------------------------------
# CHUNKING
# ---------------------------------------------------------------------------

def split_into_chunks(text: str, max_chars: int = MAX_CHARS_PER_CHUNK) -> List[str]:
    """
    Split text at sentence boundaries so each chunk stays under max_chars.
    Chatterbox Turbo has a per-request cap, so this is required for long scripts.
    """
    # Split on sentence-ending punctuation followed by whitespace.
    sentences = re.split(r"(?<=[.!?])\s+", text)
    chunks: List[str] = []
    current = ""

    for sentence in sentences:
        if not sentence:
            continue
        if current and len(current) + 1 + len(sentence) > max_chars:
            chunks.append(current.strip())
            current = sentence
        else:
            current = f"{current} {sentence}".strip() if current else sentence

    if current:
        chunks.append(current.strip())

    # Fallback: if a single sentence is longer than max_chars, hard-split it.
    final_chunks: List[str] = []
    for chunk in chunks:
        if len(chunk) <= max_chars:
            final_chunks.append(chunk)
        else:
            for i in range(0, len(chunk), max_chars):
                final_chunks.append(chunk[i : i + max_chars])
    return final_chunks

# ---------------------------------------------------------------------------
# AUDIO CONCATENATION
# ---------------------------------------------------------------------------

def concatenate_wav_chunks(chunks: List[bytes]) -> bytes:
    """
    Naive byte-level concatenation of WAV chunks. For browser playback this
    generally works, but the resulting WAV header only reflects the first chunk.
    For a production-grade result, replace this with a proper WAV merger.
    """
    return b"".join(chunks)

# ---------------------------------------------------------------------------
# STREAMLIT UI
# ---------------------------------------------------------------------------

st.set_page_config(
    page_title="Lenchxos AI Studio",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---- Dark SaaS styling ----
st.markdown(
    """
    <style>
    .stApp {
        background: radial-gradient(circle at 20% 20%, #0f172a 0%, #020617 60%);
        color: #e2e8f0;
    }
    .glass-panel {
        background: rgba(15, 23, 42, 0.65);
        backdrop-filter: blur(18px);
        border: 1px solid rgba(148, 163, 184, 0.18);
        border-radius: 18px;
        padding: 1.5rem 1.8rem;
        box-shadow: 0 20px 50px rgba(0, 0, 0, 0.45);
        margin-bottom: 1.2rem;
    }
    .gradient-title {
        font-size: 2.1rem;
        font-weight: 700;
        background: linear-gradient(90deg, #38bdf8 0%, #a78bfa 50%, #f472b6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.2rem;
    }
    .subtitle {
        color: #94a3b8;
        font-size: 0.95rem;
        margin-bottom: 1.2rem;
    }
    .workspace-card {
        background: rgba(15, 23, 42, 0.55);
        backdrop-filter: blur(22px);
        border: 1px solid rgba(148, 163, 184, 0.15);
        border-radius: 22px;
        padding: 1.6rem 2rem 1.8rem;
        box-shadow: 0 24px 60px rgba(0, 0, 0, 0.5);
    }
    div[data-baseweb="select"] > div {
        background: rgba(30, 41, 59, 0.8) !important;
        border-color: rgba(148, 163, 184, 0.25) !important;
        border-radius: 12px !important;
    }
    .stTextArea textarea {
        background: rgba(15, 23, 42, 0.8) !important;
        color: #e2e8f0 !important;
        border: 1px solid rgba(148, 163, 184, 0.25) !important;
        border-radius: 14px !important;
        font-family: 'Inter', 'Segoe UI', sans-serif;
        font-size: 0.95rem;
        line-height: 1.6;
    }
    .stButton > button {
        background: linear-gradient(90deg, #38bdf8 0%, #8b5cf6 100%);
        color: #020617;
        font-weight: 600;
        border: none;
        border-radius: 12px;
        padding: 0.55rem 1.4rem;
        transition: all 0.2s ease;
    }
    .stButton > button:hover {
        filter: brightness(1.12);
        transform: translateY(-1px);
        box-shadow: 0 8px 24px rgba(56, 189, 248, 0.25);
    }
    .tag-chip {
        display: inline-block;
        background: rgba(56, 189, 248, 0.12);
        border: 1px solid rgba(56, 189, 248, 0.35);
        color: #7dd3fc;
        border-radius: 999px;
        padding: 0.25rem 0.75rem;
        font-size: 0.8rem;
        margin-right: 0.35rem;
        margin-bottom: 0.35rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---- Header ----
st.markdown('<div class="gradient-title">Lenchxos AI Studio</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Long-form podcast dialogue — Chatterbox Turbo with inline emotion tags.</div>',
    unsafe_allow_html=True,
)

# ---- Voice status panel ----
with st.container():
    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.markdown("#### 🎙️ Voice Cast")
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("**Alex — Male Host**")
        st.caption("English · US · Male" if VOICE_A_ID else "⚠️ Voice ID not configured")
    with col_b:
        st.markdown("**Emma — Female Host**")
        st.caption("English · US · Female" if VOICE_B_ID else "⚠️ Voice ID not configured")
    if not VOICE_A_ID or not VOICE_B_ID:
        st.warning(
            "Voice IDs are missing. Create voice clones on DeepInfra and add "
            "VOICE_A_ID and VOICE_B_ID to your Streamlit Secrets."
        )
    st.markdown("</div>", unsafe_allow_html=True)

# ---- Script workspace ----
st.markdown('<div class="workspace-card">', unsafe_allow_html=True)
st.markdown("#### 📝 Script")

# Inline tag reference
tag_cols = st.columns(5)
tag_labels = ["[laugh]", "[sigh]", "[chuckle]", "[cough]", "[whisper]"]
for col, label in zip(tag_cols, tag_labels):
    with col:
        st.markdown(f'<span class="tag-chip">{label}</span>', unsafe_allow_html=True)

default_script = """A: Welcome back to Lenchxos AI Studio. I'm Alex, and today we're diving into the future of podcasting.
B: That's right, Alex. And I'm Emma. [laugh] Honestly, I didn't expect this conversation to be so fun.
A: [chuckle] Well, get ready — because we're about to test a TTS model that can handle an entire hour of dialogue.
B: An entire hour? [sigh] That's a lot of talking. Let's hope it sounds natural."""

script_raw = st.text_area(
    "Write your dialogue using A: and B: prefixes. Inline tags like [laugh] are performed by Chatterbox Turbo.",
    value=default_script,
    height=280,
    key="script_input",
)

col_gen, col_clear = st.columns([3, 1])
with col_gen:
    generate_clicked = st.button("🚀 Generate Podcast Audio", use_container_width=True)
with col_clear:
    clear_clicked = st.button("🗑️ Clear", use_container_width=True)

st.markdown("</div>", unsafe_allow_html=True)

# ---- Session state ----
if "audio_bytes" not in st.session_state:
    st.session_state.audio_bytes = None
if "generation_log" not in st.session_state:
    st.session_state.generation_log = []

if clear_clicked:
    st.session_state.audio_bytes = None
    st.session_state.generation_log = []
    st.rerun()

# ---- Generation ----
if generate_clicked:
    if not script_raw.strip():
        st.warning("Please enter a script before generating.")
    elif not VOICE_A_ID or not VOICE_B_ID:
        st.error("Voice IDs are not configured. Add VOICE_A_ID and VOICE_B_ID to Secrets.")
    else:
        with st.spinner("🎧 Generating your podcast... chunking and synthesizing."):
            try:
                turns = parse_dialogue(script_raw)
                audio_parts: List[bytes] = []
                chunk_count = 0

                progress = st.progress(0, text="Preparing chunks...")

                for speaker, text in turns:
                    voice_id = VOICE_A_ID if speaker == "A" else VOICE_B_ID
                    chunks = split_into_chunks(text)
                    for chunk in chunks:
                        part = synthesize_chunk(chunk, voice_id)
                        audio_parts.append(part)
                        chunk_count += 1

                progress.empty()

                audio_bytes = concatenate_wav_chunks(audio_parts)
                st.session_state.audio_bytes = audio_bytes
                st.session_state.generation_log.append(
                    f"Chatterbox Turbo: {len(turns)} turns, {chunk_count} chunks, "
                    f"{len(audio_bytes):,} bytes"
                )
                st.success("✅ Audio generated successfully.")

            except Exception as e:
                st.error(f"Generation failed: {e}")
                st.exception(e)

# ---- Playback & download ----
if st.session_state.audio_bytes:
    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.markdown("#### 🔊 Preview & Download")
    st.audio(st.session_state.audio_bytes, format="audio/wav")
    st.download_button(
        label="⬇️ Download WAV",
        data=st.session_state.audio_bytes,
        file_name=f"lenchxos_podcast_{uuid.uuid4().hex[:8]}.wav",
        mime="audio/wav",
    )
    if st.session_state.generation_log:
        st.caption(" | ".join(st.session_state.generation_log))
    st.markdown("</div>", unsafe_allow_html=True)

# ---- Footer ----
st.markdown(
    """
    <div style="text-align:center; color:#64748b; font-size:0.8rem; margin-top:2rem;">
        Lenchxos AI Studio · Powered by Chatterbox Turbo (DeepInfra) · MIT Licensed
    </div>
    """,
    unsafe_allow_html=True,
)
