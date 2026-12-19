import io
import re
import time
import wave
import requests
import streamlit as st

# ==============================================================================
# LENCHXOS AI STUDIO — PAGE CONFIG
# ==============================================================================
st.set_page_config(
    page_title="Lenchxos AI Studio",
    page_icon="⚡",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ==============================================================================
# SAAS STUDIO CSS  (identical to MOSS studio look)
# ==============================================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    .stApp {
        background:
            radial-gradient(900px 420px at 12% -8%, rgba(99, 102, 241, 0.18), transparent 55%),
            radial-gradient(800px 380px at 92% 2%, rgba(168, 85, 247, 0.12), transparent 55%),
            #07080C;
        color: #F8FAFC;
    }

    header {
        background: transparent !important;
        height: 2.75rem;
    }

    #MainMenu, footer {
        visibility: hidden;
    }

    .block-container {
        max-width: 980px;
        padding-top: 1.2rem;
        padding-bottom: 5rem;
    }

    /* Top Studio Bar */
    .studio-nav {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 14px 18px;
        margin-bottom: 22px;
        border-radius: 16px;
        background: rgba(13, 15, 23, 0.78);
        border: 1px solid rgba(255, 255, 255, 0.075);
        backdrop-filter: blur(18px);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.35);
    }

    .brand-wrap {
        display: flex;
        align-items: center;
        gap: 12px;
    }

    .brand-mark {
        width: 36px;
        height: 36px;
        border-radius: 10px;
        background: linear-gradient(135deg, #6366F1 0%, #8B5CF6 55%, #EC4899 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
        font-size: 1rem;
        color: #fff;
        box-shadow: 0 8px 22px rgba(99, 102, 241, 0.45);
    }

    .brand-name {
        font-size: 1.05rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        color: #FFFFFF;
        line-height: 1.1;
    }

    .brand-sub {
        font-size: 0.72rem;
        color: #8B93A7;
        font-family: 'JetBrains Mono', monospace;
    }

    .engine-pill {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        font-size: 0.72rem;
        font-weight: 600;
        font-family: 'JetBrains Mono', monospace;
        color: #A5B4FC;
        background: rgba(99, 102, 241, 0.12);
        border: 1px solid rgba(99, 102, 241, 0.28);
        padding: 6px 11px;
        border-radius: 999px;
    }

    .live-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: #34D399;
        box-shadow: 0 0 8px #34D399;
        animation: pulseDot 1.8s infinite;
    }

    @keyframes pulseDot {
        0%, 100% { opacity: 1; transform: scale(1); }
        50% { opacity: 0.4; transform: scale(0.8); }
    }

    /* Clean Micro Headers */
    .field-head {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 6px;
        margin-top: 4px;
    }

    .field-label {
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 0.07em;
        text-transform: uppercase;
        color: #94A3B8;
    }

    .badge-en {
        display: inline-block;
        font-size: 0.68rem;
        font-weight: 700;
        font-family: 'JetBrains Mono', monospace;
        padding: 2px 7px;
        border-radius: 6px;
        background: rgba(56, 189, 248, 0.14);
        color: #7DD3FC;
        border: 1px solid rgba(56, 189, 248, 0.32);
    }

    .badge-manual {
        display: inline-block;
        font-size: 0.68rem;
        font-weight: 700;
        font-family: 'JetBrains Mono', monospace;
        padding: 2px 7px;
        border-radius: 6px;
        background: rgba(250, 204, 21, 0.14);
        color: #FDE047;
        border: 1px solid rgba(250, 204, 21, 0.32);
    }

    /* Selectbox & Inputs */
    div[data-baseweb="select"] > div {
        background-color: #0D1018 !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
        min-height: 44px !important;
        color: #F1F5F9 !important;
        font-size: 0.88rem !important;
        transition: border-color 0.18s ease, box-shadow 0.18s ease;
    }

    div[data-baseweb="select"] > div:hover,
    div[data-baseweb="select"] > div:focus-within {
        border-color: rgba(129, 140, 248, 0.65) !important;
        box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.14);
    }

    div[data-baseweb="popover"] ul {
        background-color: #0D1018 !important;
        border: 1px solid rgba(255, 255, 255, 0.12) !important;
    }

    .stTextInput input {
        background-color: #0B0E16 !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
        color: #F1F5F9 !important;
        font-size: 0.85rem !important;
        font-family: 'JetBrains Mono', monospace !important;
        padding: 11px 14px !important;
        transition: border-color 0.18s ease, box-shadow 0.18s ease;
    }

    .stTextInput input:focus {
        border-color: #818CF8 !important;
        box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.16) !important;
    }

    .stTextArea textarea {
        background-color: #0B0E16 !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 14px !important;
        color: #F1F5F9 !important;
        font-size: 0.95rem !important;
        line-height: 1.7 !important;
        padding: 16px !important;
        font-family: 'Inter', sans-serif !important;
        transition: border-color 0.18s ease, box-shadow 0.18s ease;
    }

    .stTextArea textarea:focus {
        border-color: #818CF8 !important;
        box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.16) !important;
    }

    /* Emotion Chips */
    button[kind="secondary"] {
        background: rgba(22, 26, 38, 0.85) !important;
        color: #CBD5E1 !important;
        border: 1px solid rgba(255, 255, 255, 0.085) !important;
        border-radius: 9px !important;
        font-size: 0.78rem !important;
        font-weight: 600 !important;
        font-family: 'JetBrains Mono', monospace !important;
        padding: 5px 8px !important;
        transition: all 0.15s ease !important;
    }

    button[kind="secondary"]:hover {
        background: rgba(99, 102, 241, 0.18) !important;
        border-color: rgba(129, 140, 248, 0.55) !important;
        color: #FFFFFF !important;
        transform: translateY(-1px);
    }

    /* Primary Render Button */
    button[kind="primary"] {
        background: linear-gradient(135deg, #6366F1 0%, #8B5CF6 52%, #EC4899 100%) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 13px 22px !important;
        font-weight: 700 !important;
        font-size: 0.95rem !important;
        letter-spacing: -0.01em;
        box-shadow: 0 12px 28px rgba(99, 102, 241, 0.34) !important;
        transition: transform 0.18s ease, box-shadow 0.18s ease, filter 0.18s ease !important;
        width: 100%;
    }

    button[kind="primary"]:hover {
        transform: translateY(-1px);
        box-shadow: 0 16px 34px rgba(139, 92, 246, 0.45) !important;
        filter: brightness(1.06);
    }

    /* Minimal Telemetry Line */
    .telemetry {
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 12px;
        padding: 10px 2px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.76rem;
        color: #7B849A;
    }

    .telemetry strong {
        color: #E2E8F0;
        font-weight: 600;
    }

    /* Output Dock */
    .output-shell {
        margin-top: 22px;
        padding: 20px 22px;
        border-radius: 18px;
        background: linear-gradient(180deg, rgba(16, 185, 129, 0.08) 0%, rgba(13, 15, 23, 0.85) 100%);
        border: 1px solid rgba(52, 211, 153, 0.24);
        box-shadow: 0 18px 40px rgba(0, 0, 0, 0.35);
    }

    audio {
        width: 100%;
        margin-top: 8px;
        margin-bottom: 10px;
        border-radius: 10px;
    }

    .stDownloadButton button {
        background: rgba(52, 211, 153, 0.14) !important;
        color: #6EE7B7 !important;
        border: 1px solid rgba(52, 211, 153, 0.38) !important;
        border-radius: 11px !important;
        font-weight: 600 !important;
        padding: 10px 18px !important;
        width: 100%;
        transition: all 0.18s ease !important;
    }

    .stDownloadButton button:hover {
        background: rgba(52, 211, 153, 0.24) !important;
        border-color: #34D399 !important;
        transform: translateY(-1px);
    }

    .voice-meta {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.71rem;
        color: #64748B;
        margin-top: 6px;
        line-height: 1.4;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# API CONFIG — CHATTERBOX TURBO (DEEPINFRA)
# ==============================================================================
DEEPINFRA_BASE = "https://api.deepinfra.com"
CHATTERBOX_ENDPOINT = f"{DEEPINFRA_BASE}/v1/inference/ResembleAI/chatterbox-turbo"
VOICES_ENDPOINT = f"{DEEPINFRA_BASE}/v1/voices"

# Safe per-request character cap for Chatterbox Turbo (~40s audio limit).
MAX_CHARS_PER_CHUNK = 800

try:
    API_KEY = st.secrets["DEEPINFRA_KEY"]
except Exception:
    st.error("Missing `DEEPINFRA_KEY` in Streamlit Secrets.")
    st.stop()

AUTH_HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}


# ==============================================================================
# VOICE LIBRARY (DeepInfra user-created voice clones)
# ==============================================================================
@st.cache_data(ttl=3600, show_spinner=False)
def _fetch_deepinfra_voices(api_key: str) -> list[dict]:
    try:
        resp = requests.get(
            VOICES_ENDPOINT,
            headers={"Authorization": f"Bearer {api_key}"},
            timeout=20,
        )
        resp.raise_for_status()
        data = resp.json()
        if isinstance(data, list):
            return data
        # Handle wrapped payloads defensively
        for key in ("voices", "data", "results", "items"):
            if isinstance(data, dict) and key in data and isinstance(data[key], list):
                return data[key]
        return []
    except Exception:
        return []


def fetch_voices_safe(api_key: str) -> tuple[list[dict], str | None]:
    for attempt in range(2):
        try:
            voices = _fetch_deepinfra_voices(api_key)
            if voices:
                return voices, None
        except Exception as e:
            if attempt == 1:
                return [], str(e)
            time.sleep(1.2)
    return [], "voice catalog unavailable"


def build_cast_list(raw_voices: list[dict]) -> list[dict]:
    """Normalize DeepInfra voice objects into a clean picker list."""
    cast = []
    for i, v in enumerate(raw_voices):
        vid = v.get("voice_id") or v.get("id") or v.get("uuid")
        if not vid:
            continue
        raw_name = str(v.get("name") or v.get("display_name") or "").strip()
        persona = raw_name or f"Voice {vid[:8]}"
        # Guess gender for badge display; not critical.
        gender_raw = str(v.get("gender") or v.get("sex") or "").lower()
        gender = "female" if any(t in gender_raw for t in ("f", "female", "woman", "女")) else "male"
        tag = "[F]" if gender == "female" else "[M]"
        display = f"{tag} {persona}"
        cast.append(
            {
                "label": display,
                "persona": persona,
                "gender": gender,
                "raw_name": raw_name or vid[:6],
                "voice_id": str(vid),
            }
        )
    cast.sort(key=lambda x: (x["gender"], x["persona"].lower()))
    return cast


# ==============================================================================
# TOP STUDIO BAR
# ==============================================================================
st.markdown(
    """
    <div class="studio-nav">
        <div class="brand-wrap">
            <div class="brand-mark">L</div>
            <div>
                <div class="brand-name">Lenchxos AI Studio</div>
                <div class="brand-sub">chatterbox turbo podcast workspace</div>
            </div>
        </div>
        <div class="engine-pill"><span class="live-dot"></span> CHATTERBOX TURBO</div>
    </div>
    """,
    unsafe_allow_html=True,
)

raw_voices, fetch_err = fetch_voices_safe(API_KEY)
cast = build_cast_list(raw_voices)

if fetch_err:
    st.caption(
        f"Voice catalog unavailable ({fetch_err.split(':')[0]}). "
        "Use Manual Voice ID mode below."
    )


# ==============================================================================
# VOICE PICKER (catalog + manual override)
# ==============================================================================
def render_voice_picker(col, title: str, key_prefix: str, default_gender: str):
    with col:
        st.markdown(f'<div class="field-label">{title}</div>', unsafe_allow_html=True)

        manual_mode = st.checkbox(
            "Manual voice ID",
            key=f"{key_prefix}_manual",
            help="Paste a voice ID from your DeepInfra account instead of picking from the catalog.",
        )

        if manual_mode:
            manual_id = st.text_input(
                f"{title} voice ID",
                key=f"{key_prefix}_manual_id",
                placeholder="e.g. abcd1234abcd1234abcd",
                label_visibility="collapsed",
            ).strip()
            chosen = {
                "label": f"Custom · {manual_id[:10]}…" if manual_id else "Custom · (empty)",
                "persona": "Manual",
                "gender": default_gender,
                "raw_name": manual_id[:8] if manual_id else "(none)",
                "voice_id": manual_id,
            }
            st.markdown(
                f'<div class="voice-meta"><span class="badge-manual">MANUAL</span> '
                f'&nbsp;id: {manual_id[:16] + "…" if len(manual_id) > 16 else manual_id or "(empty)"}</div>',
                unsafe_allow_html=True,
            )
            return chosen

        # Catalog mode
        if not cast:
            st.caption("No voices found in your DeepInfra account. Enable Manual mode.")
            return {
                "label": "(no voices)",
                "persona": "—",
                "gender": default_gender,
                "raw_name": "(none)",
                "voice_id": "",
            }

        # Prefer voices matching the requested default gender.
        preferred = [v for v in cast if v["gender"] == default_gender]
        pool = preferred or cast
        labels = [v["label"] for v in pool]
        default_idx = 0

        selected_label = st.selectbox(
            title,
            labels,
            index=default_idx,
            key=f"{key_prefix}_select",
            label_visibility="collapsed",
        )
        chosen = next(v for v in pool if v["label"] == selected_label)

        badge_cls = "badge-en"
        badge_txt = "MALE" if chosen["gender"] == "male" else "FEMALE"
        st.markdown(
            f'<div class="voice-meta"><span class="{badge_cls}">{badge_txt}</span> '
            f'&nbsp;raw: {chosen["raw_name"]} · id: {chosen["voice_id"][:8]}…</div>',
            unsafe_allow_html=True,
        )
        return chosen


col_a, col_b = st.columns(2, gap="medium")
speaker_a = render_voice_picker(col_a, "HOST A · PRIMARY VOICE", "host_a", "male")
speaker_b = render_voice_picker(col_b, "HOST B · CO-HOST VOICE", "host_b", "female")

# ==============================================================================
# SCRIPT CANVAS + EMOTION TOOLBAR
# ==============================================================================
if "script_text" not in st.session_state:
    st.session_state["script_text"] = (
        "A: Welcome back to Lenchxos AI Studio. I'm Alex, and today we're diving into podcasting.\n"
        "B: [laugh] I'm genuinely excited. It only took us three years of planning!\n"
        "A: [chuckle] Better late than never. Let's dive right into the workflow.\n"
        "B: [sigh] Please keep the dad jokes to a minimum this time."
    )


def insert_tag(tag: str):
    st.session_state["script_text"] = st.session_state["script_text"].rstrip() + f" {tag} "


st.markdown(
    '<div class="field-label" style="margin-top:18px;">DIALOGUE SCRIPT · USE A: / B: PREFIXES</div>',
    unsafe_allow_html=True,
)

# Chatterbox Turbo supported tags
tag_cols = st.columns(6, gap="small")
QUICK_TAGS = ["[laugh]", "[chuckle]", "[sigh]", "[gasp]", "[cough]", "[groan]"]
for idx, tag in enumerate(QUICK_TAGS):
    with tag_cols[idx]:
        st.button(tag, key=f"chip_{idx}", on_click=insert_tag, args=(tag,), use_container_width=True)

script_text = st.text_area(
    "Dialogue Script",
    key="script_text",
    height=230,
    label_visibility="collapsed",
)


# ==============================================================================
# PARSER · CHUNKER · WAV STITCHER
# ==============================================================================
def parse_script(raw: str) -> list[dict]:
    segments = []
    current_speaker = "speaker_a"
    for line in raw.splitlines():
        line = line.strip()
        if not line:
            continue
        upper = line.upper()
        if upper.startswith("SPEAKER A:") or upper.startswith("A:"):
            current_speaker = "speaker_a"
            text = line.split(":", 1)[1].strip()
        elif upper.startswith("SPEAKER B:") or upper.startswith("B:"):
            current_speaker = "speaker_b"
            text = line.split(":", 1)[1].strip()
        else:
            text = line

        if text:
            if segments and segments[-1]["speaker"] == current_speaker:
                segments[-1]["text"] += " " + text
            else:
                segments.append({"speaker": current_speaker, "text": text})
    return segments


def split_into_chunks(text: str, max_chars: int = MAX_CHARS_PER_CHUNK) -> list[str]:
    if len(text) <= max_chars:
        return [text]
    sentences = re.split(r"(?<=[.!?])\s+", text)
    chunks, current = [], ""
    for sent in sentences:
        if not sent:
            continue
        if current and len(current) + 1 + len(sent) > max_chars:
            chunks.append(current.strip())
            current = sent
        else:
            current = f"{current} {sent}".strip() if current else sent
    if current:
        chunks.append(current.strip())

    # Fallback hard-split for any single over-long sentence
    final = []
    for c in chunks:
        if len(c) <= max_chars:
            final.append(c)
        else:
            for i in range(0, len(c), max_chars):
                final.append(c[i:i + max_chars])
    return final or [text]


def concatenate_wav(chunks: list[bytes]) -> bytes:
    """Properly concatenate WAV chunks using the wave module."""
    if not chunks:
        return b""
    if len(chunks) == 1:
        return chunks[0]
    try:
        out_buf = io.BytesIO()
        with wave.open(out_buf, "wb") as out_wav:
            params_set = False
            for chunk in chunks:
                with wave.open(io.BytesIO(chunk), "rb") as in_wav:
                    if not params_set:
                        out_wav.setparams(in_wav.getparams())
                        params_set = True
                    out_wav.writeframes(in_wav.readframes(in_wav.getnframes()))
        return out_buf.getvalue()
    except wave.Error:
        # If any chunk isn't a valid WAV, fall back to byte concat.
        return b"".join(chunks)


# ==============================================================================
# TELEMETRY
# ==============================================================================
segments = parse_script(script_text)
total_chars = sum(len(s["text"]) for s in segments)

# Predict chunk count
predicted_chunks = sum(len(split_into_chunks(s["text"])) for s in segments)

est_sec = int(total_chars / 13.5) if total_chars else 0
est_min, est_rem = divmod(est_sec, 60)
est_cost = total_chars / 1_000_000  # $1 / 1M chars on DeepInfra

st.markdown(
    f"""
    <div class="telemetry">
        <span>TURNS <strong>{len(segments)}</strong></span>
        <span>CHARS <strong>{total_chars:,}</strong></span>
        <span>CHUNKS <strong>{predicted_chunks}</strong></span>
        <span>EST. RUNTIME <strong>~{est_min}m {est_rem:02d}s</strong></span>
        <span>EST. COST <strong>${est_cost:.4f}</strong></span>
    </div>
    """,
    unsafe_allow_html=True,
)

if total_chars > 100000:
    st.warning(
        "Script exceeds ~100,000 characters. Very long scripts may take several minutes. "
        "Consider splitting into parts for reliability."
    )

# ==============================================================================
# RENDER BAR
# ==============================================================================
render_col1, render_col2 = st.columns([3, 1], gap="medium")
with render_col1:
    generate_clicked = st.button("Generate Podcast Master", type="primary")
with render_col2:
    model_choice = st.selectbox(
        "Model",
        ["chatterbox-turbo"],
        index=0,
        label_visibility="collapsed",
    )

# ==============================================================================
# SYNTHESIS
# ==============================================================================
def synth_chunk(text: str, voice_id: str) -> bytes:
    payload = {
        "input": text,
        "voice": voice_id,
        "response_format": "wav",
        "exaggeration": 0.5,
    }
    resp = requests.post(
        CHATTERBOX_ENDPOINT,
        headers=AUTH_HEADERS,
        json=payload,
        timeout=180,
    )
    resp.raise_for_status()
    return resp.content


if generate_clicked:
    if not segments:
        st.error("No dialogue lines found. Prefix lines with `A:` or `B:`.")
    elif not speaker_a["voice_id"] or not speaker_b["voice_id"]:
        st.error("One or both voice IDs are empty. Pick a voice or paste a manual ID.")
    else:
        audio_parts: list[bytes] = []
        chunk_count = 0
        failed = False

        progress = st.progress(0, text="Preparing chunks…")

        # Flatten (speaker, text) → list of (speaker, chunk) for progress tracking
        jobs = []
        for seg in segments:
            chunks = split_into_chunks(seg["text"])
            for c in chunks:
                jobs.append((seg["speaker"], c))

        for i, (spk, chunk) in enumerate(jobs):
            voice_id = speaker_a["voice_id"] if spk == "speaker_a" else speaker_b["voice_id"]
            try:
                part = synth_chunk(chunk, voice_id)
                audio_parts.append(part)
                chunk_count += 1
            except requests.RequestException as e:
                st.error(f"Chunk {i + 1}/{len(jobs)} failed: {e}")
                failed = True
                break
            progress.progress(
                (i + 1) / len(jobs),
                text=f"Synthesizing chunk {i + 1} of {len(jobs)}…",
            )

        progress.empty()

        if not failed and audio_parts:
            try:
                audio_bytes = concatenate_wav(audio_parts)
                st.session_state["audio_bytes"] = audio_bytes
                st.session_state["audio_meta"] = {
                    "cast": f"{speaker_a['persona']} × {speaker_b['persona']}",
                    "turns": len(segments),
                    "chars": total_chars,
                    "chunks": chunk_count,
                }
            except Exception as e:
                st.error(f"Audio concatenation failed: {e}")

# ==============================================================================
# OUTPUT DOCK
# ==============================================================================
if "audio_bytes" in st.session_state:
    meta = st.session_state.get("audio_meta", {})
    st.markdown(
        f"""
        <div class="output-shell">
            <div class="field-head" style="margin-bottom:2px;">
                <span class="field-label">MASTER OUTPUT</span>
                <span class="badge-en">WAV · READY</span>
            </div>
            <div class="voice-meta" style="margin-bottom:10px;">
                {meta.get('cast', '')} · {meta.get('turns', 0)} turns ·
                {meta.get('chunks', 0)} chunks · {meta.get('chars', 0):,} chars
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.audio(st.session_state["audio_bytes"], format="audio/wav")
    st.download_button(
        "Download Podcast WAV",
        data=st.session_state["audio_bytes"],
        file_name="lenchxos_podcast.wav",
        mime="audio/wav",
    )
