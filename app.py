import re
import time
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
# SAAS STUDIO CSS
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

    /* Clean Micro Headers (No heavy boxes) */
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

    .badge-zh {
        display: inline-block;
        font-size: 0.68rem;
        font-weight: 700;
        font-family: 'JetBrains Mono', monospace;
        padding: 2px 7px;
        border-radius: 6px;
        background: rgba(244, 114, 182, 0.14);
        color: #F9A8D4;
        border: 1px solid rgba(244, 114, 182, 0.32);
    }

    /* Streamlit Selectbox & Inputs */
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
# API & FALLBACKS
# ==============================================================================
BASE_URL = "https://api.mosi.cn"

# Default working IDs from your account in case /voices temporarily 502s
FALLBACK_VOICE_IDS = [
    "caaa4b83-ab96-4bae-ba22-8ab7478ee19d",  # E1
    "18921c0f-537b-5a63-b6c3-3958cf83bd8c",  # 11
]

try:
    API_KEY = st.secrets["MOSS_API_KEY"]
except Exception:
    st.error("Missing `MOSS_API_KEY` in Streamlit Secrets.")
    st.stop()

AUTH_HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
    "Platform": "moss-platform",
}

# ==============================================================================
# VOICE PERSONA & LANGUAGE CLASSIFIER
# ==============================================================================
CJK_RE = re.compile(r"[\u4e00-\u9fff]")

EN_MALE_NAMES = ["Alex", "Leo", "Daniel", "Marcus", "Ethan", "Noah", "Lucas", "Julian"]
EN_MALE_STYLES = ["Warm Male Host", "Deep Male Host", "Energetic Male Host", "Studio Male Narrator"]

EN_FEMALE_NAMES = ["Emma", "Sophia", "Mia", "Olivia", "Ava", "Chloe", "Maya", "Hannah"]
EN_FEMALE_STYLES = ["Warm Female Host", "Bright Female Host", "Calm Female Host", "Studio Female Host"]

ZH_MALE_NAMES = ["Wei", "Chen", "Jun", "Hao", "Lin", "Ming", "Tao", "Zhe"]
ZH_MALE_STYLES = ["Mandarin Male Host", "Warm Male (ZH)", "Studio Male (ZH)", "Broadcast Male (ZH)"]

ZH_FEMALE_NAMES = ["Mei", "Lina", "Xinyi", "Jing", "Yan", "Qing", "Rou", "Yue"]
ZH_FEMALE_STYLES = ["Mandarin Female Host", "Warm Female (ZH)", "Studio Female (ZH)", "Broadcast Female (ZH)"]


def detect_language(v: dict) -> str:
    """
    Classify voice as 'EN' (English) or 'ZH' (Chinese).
    Handles E1/E2 English presets, CJK names, language metadata, and numeric Chinese presets like 11.
    """
    name = str(v.get("name") or v.get("display_name") or "").strip()
    meta = " ".join(
        str(v.get(k, "")).lower()
        for k in ("language", "lang", "locale", "description", "category", "tags")
    )

    # Explicit CJK characters in voice name/description -> Chinese
    if CJK_RE.search(name) or CJK_RE.search(meta):
        return "ZH"

    # English preset codes like E1, E2, M1_EN or language fields
    if re.match(r"^[eE]\d+$", name) or re.search(r"\b(en|eng|english|us|uk)\b", meta):
        return "EN"

    # Chinese metadata markers
    if re.search(r"\b(zh|zho|chn|chinese|cmn|mandarin)\b", meta):
        return "ZH"

    # Pure numeric preset codes like "11", "1", "2" in MOSS are typically Chinese/multilingual presets
    if re.match(r"^\d+$", name):
        return "ZH"

    # Fallback: E-prefixed names are English
    if name.upper().startswith("E"):
        return "EN"

    return "ZH"


def detect_gender(v: dict, fallback_index: int) -> str:
    raw = " ".join(
        str(v.get(k, "")).lower()
        for k in ("gender", "sex", "name", "display_name", "description", "tags")
    )
    if any(tok in raw for tok in ("female", "woman", "girl", "女", "f1", "f0")):
        return "female"
    if any(tok in raw for tok in ("male", "man", "boy", "男", "m1", "m0")):
        return "male"
    return "male" if fallback_index % 2 == 0 else "female"


def build_cast_list(raw_voices: list[dict]) -> list[dict]:
    counters = {
        ("EN", "male"): 0,
        ("EN", "female"): 0,
        ("ZH", "male"): 0,
        ("ZH", "female"): 0,
    }
    cast = []

    for i, v in enumerate(raw_voices):
        vid = v.get("id")
        if not vid:
            continue

        raw_name = str(v.get("name") or v.get("display_name") or "").strip()
        lang = detect_language(v)
        gender = detect_gender(v, i)
        idx = counters[(lang, gender)]
        counters[(lang, gender)] += 1

        if lang == "EN" and gender == "male":
            persona = EN_MALE_NAMES[idx % len(EN_MALE_NAMES)]
            style = EN_MALE_STYLES[idx % len(EN_MALE_STYLES)]
            code = f"EN · M"
        elif lang == "EN" and gender == "female":
            persona = EN_FEMALE_NAMES[idx % len(EN_FEMALE_NAMES)]
            style = EN_FEMALE_STYLES[idx % len(EN_FEMALE_STYLES)]
            code = f"EN · F"
        elif lang == "ZH" and gender == "male":
            persona = ZH_MALE_NAMES[idx % len(ZH_MALE_NAMES)]
            style = ZH_MALE_STYLES[idx % len(ZH_MALE_STYLES)]
            code = f"ZH · M"
        else:
            persona = ZH_FEMALE_NAMES[idx % len(ZH_FEMALE_NAMES)]
            style = ZH_FEMALE_STYLES[idx % len(ZH_FEMALE_STYLES)]
            code = f"ZH · F"

        tag = "[EN]" if lang == "EN" else "[ZH]"
        display = f"{tag} {persona} — {style}" + (f" ({raw_name})" if raw_name and raw_name != vid[:8] else "")

        cast.append(
            {
                "label": display,
                "persona": persona,
                "style": style,
                "lang": lang,
                "gender": gender,
                "code": code,
                "raw_name": raw_name or vid[:6],
                "voice_id": vid,
            }
        )

    # Ensure clean ordering: English Male, English Female, Chinese Male, Chinese Female
    order = {("EN", "male"): 0, ("EN", "female"): 1, ("ZH", "male"): 2, ("ZH", "female"): 3}
    cast.sort(key=lambda x: (order[(x["lang"], x["gender"])], x["persona"]))
    return cast


# ==============================================================================
# FETCH VOICES (Single-page + Retry + Fallback)
# ==============================================================================
@st.cache_data(ttl=3600, show_spinner=False)
def _fetch_voices_raw(api_key: str, limit: int = 100) -> list[dict]:
    resp = requests.get(
        f"{BASE_URL}/v1/audio/voices",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Platform": "moss-platform",
        },
        params={"limit": limit},
        timeout=25,
    )
    resp.raise_for_status()
    return resp.json().get("data", [])


def fetch_voices_safe(api_key: str) -> tuple[list[dict], str | None]:
    last_err = None
    for attempt in range(3):
        try:
            return _fetch_voices_raw(api_key), None
        except requests.RequestException as e:
            last_err = str(e)
            if attempt < 2:
                time.sleep(1.5 * (attempt + 1))

    # Fallback so studio still works if /voices returns 502
    fallback_raw = [
        {"id": FALLBACK_VOICE_IDS[0], "name": "E1", "gender": "female", "language": "en"},
        {"id": FALLBACK_VOICE_IDS[1], "name": "11", "gender": "male", "language": "zh"},
    ]
    return fallback_raw, last_err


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
                <div class="brand-sub">multi-speaker neural podcast workspace</div>
            </div>
        </div>
        <div class="engine-pill"><span class="live-dot"></span> MOSS-TTSD 1.0</div>
    </div>
    """,
    unsafe_allow_html=True,
)

raw_voices, fetch_err = fetch_voices_safe(API_KEY)
cast = build_cast_list(raw_voices)

if fetch_err:
    st.caption(f"Voice catalog fallback active ({fetch_err.split(':')[0]}). Showing cached studio presets.")


# ==============================================================================
# VOICE CAST STRIP (With Manual Voice ID Override)
# ==============================================================================
def render_voice_picker(col, title: str, key_prefix: str, default_lang: str, default_gender: str):
    with col:
        head_col1, head_col2 = st.columns([1.5, 1])
        with head_col1:
            st.markdown(f'<div class="field-label">{title}</div>', unsafe_allow_html=True)
        with head_col2:
            lang_filter = st.selectbox(
                f"{key_prefix} language",
                ["EN (English)", "ZH (Chinese)", "All Languages"],
                index=0 if default_lang == "EN" else 1,
                key=f"{key_prefix}_lang_filter",
                label_visibility="collapsed",
            )

        # ---- NEW: Manual override toggle ----
        manual_mode = st.checkbox(
            f"Manual Voice ID ({title.split('·')[0].strip()})",
            key=f"{key_prefix}_manual_toggle",
            help="Type or paste your own voice ID instead of picking from the catalog.",
        )

        lang_code = "EN" if lang_filter.startswith("EN") else ("ZH" if lang_filter.startswith("ZH") else "ALL")

        if manual_mode:
            manual_id = st.text_input(
                f"Paste voice ID for {title}",
                key=f"{key_prefix}_manual_id",
                placeholder="e.g. caaa4b83-ab96-4bae-ba22-8ab7478ee19d",
                label_visibility="collapsed",
            ).strip()

            chosen = {
                "label": f"Custom ID: {manual_id[:12]}…" if manual_id else "Custom ID (empty)",
                "persona": "Custom",
                "style": "Manual Voice",
                "lang": lang_code if lang_code != "ALL" else "EN",
                "gender": default_gender,
                "code": f"{lang_code if lang_code != 'ALL' else 'EN'} · ?",
                "raw_name": manual_id[:8] if manual_id else "(none)",
                "voice_id": manual_id,
            }
            if not manual_id:
                st.caption("Paste a valid voice ID to enable generation with this speaker.")
            st.markdown(
                f'<div class="voice-meta"><span class="badge-en">MANUAL</span> '
                f'&nbsp;id: {manual_id[:16] + "…" if len(manual_id) > 16 else manual_id or "(empty)"}</div>',
                unsafe_allow_html=True,
            )
            return chosen

        # ---- Catalog mode (original behavior) ----
        pool = [v for v in cast if lang_code == "ALL" or v["lang"] == lang_code]
        if not pool:
            pool = cast

        preferred = [v for v in pool if v["lang"] == default_lang and v["gender"] == default_gender]
        if not preferred:
            preferred = [v for v in pool if v["gender"] == default_gender] or pool

        labels = [v["label"] for v in pool]
        default_idx = pool.index(preferred[0]) if preferred and preferred[0] in pool else 0

        selected_label = st.selectbox(
            title,
            labels,
            index=default_idx,
            key=f"{key_prefix}_select",
            label_visibility="collapsed",
        )
        chosen = next(v for v in pool if v["label"] == selected_label)

        badge_cls = "badge-en" if chosen["lang"] == "EN" else "badge-zh"
        badge_txt = "ENGLISH · EN" if chosen["lang"] == "EN" else "CHINESE · ZH"
        st.markdown(
            f'<div class="voice-meta"><span class="{badge_cls}">{badge_txt}</span> '
            f'&nbsp;{chosen["code"]} · raw: {chosen["raw_name"]} · id: {chosen["voice_id"][:8]}…</div>',
            unsafe_allow_html=True,
        )
        return chosen


col_a, col_b = st.columns(2, gap="medium")
speaker_a = render_voice_picker(col_a, "HOST A · PRIMARY VOICE", "host_a", "EN", "male")
speaker_b = render_voice_picker(col_b, "HOST B · CO-HOST VOICE", "host_b", "EN", "female")

# ==============================================================================
# SCRIPT CANVAS + EMOTION TOOLBAR
# ==============================================================================
if "script_text" not in st.session_state:
    st.session_state["script_text"] = (
        "A: Welcome back to the show! Today we're building an AI-generated podcast studio.\n"
        "B: [laugh] I'm genuinely excited. It only took us three years of planning!\n"
        "A: Better late than never. Let's dive right into the workflow.\n"
        "B: [sigh] Please keep the dad jokes to a minimum this time."
    )


def insert_tag(tag: str):
    st.session_state["script_text"] = st.session_state["script_text"].rstrip() + f" {tag} "


st.markdown('<div class="field-label" style="margin-top:18px;">DIALOGUE SCRIPT · USE A: / B: PREFIXES</div>', unsafe_allow_html=True)

tag_cols = st.columns(6, gap="small")
QUICK_TAGS = ["[laugh]", "[sigh]", "[cheerful]", "[whisper]", "[gasp]", "[cough]"]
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
# PARSER & TELEMETRY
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


segments = parse_script(script_text)
total_chars = sum(len(s["text"]) for s in segments)
est_sec = int(total_chars / 13.5) if total_chars else 0
est_min, est_rem = divmod(est_sec, 60)

st.markdown(
    f"""
    <div class="telemetry">
        <span>TURNS <strong>{len(segments)}</strong></span>
        <span>CHARS <strong>{total_chars:,}</strong></span>
        <span>EST. RUNTIME <strong>~{est_min}m {est_rem:02d}s</strong></span>
        <span>CAST <strong>{speaker_a['persona']} ({speaker_a['lang']}) × {speaker_b['persona']} ({speaker_b['lang']})</strong></span>
    </div>
    """,
    unsafe_allow_html=True,
)

if total_chars > 45000:
    st.warning("Script exceeds ~45,000 characters (~40 min). Split into two parts for single-call stability.")

# ==============================================================================
# RENDER BAR
# ==============================================================================
render_col1, render_col2 = st.columns([3, 1], gap="medium")
with render_col1:
    generate_clicked = st.button("Generate Podcast Master", type="primary")
with render_col2:
    model_choice = st.selectbox(
        "Model",
        ["moss-ttsd-1.0"],
        index=0,
        label_visibility="collapsed",
    )

if generate_clicked:
    if not segments:
        st.error("No dialogue lines found. Prefix lines with `A:` or `B:`.")
    elif not speaker_a["voice_id"] or not speaker_b["voice_id"]:
        st.error("One or both voice IDs are empty. Paste a valid voice ID or pick from the catalog.")
    else:
        payload = {
            "model": model_choice,
            "speakers": [
                {"id": "speaker_a", "voice_id": speaker_a["voice_id"]},
                {"id": "speaker_b", "voice_id": speaker_b["voice_id"]},
            ],
            "segments": segments,
            "response_format": "wav",
            "delivery_method": "audio",
        }

        with st.spinner(f"Synthesizing {speaker_a['persona']} & {speaker_b['persona']}..."):
            try:
                resp = requests.post(
                    f"{BASE_URL}/v1/audio/speech/speakers",
                    headers=AUTH_HEADERS,
                    json=payload,
                    timeout=900,
                )
                if resp.status_code != 200:
                    st.error(f"API {resp.status_code}: {resp.text}")
                else:
                    st.session_state["audio_bytes"] = resp.content
                    st.session_state["audio_meta"] = {
                        "cast": f"{speaker_a['persona']} ({speaker_a['lang']}) × {speaker_b['persona']} ({speaker_b['lang']})",
                        "turns": len(segments),
                        "chars": total_chars,
                    }
            except requests.RequestException as e:
                st.error(f"Request failed: {e}")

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
                {meta.get('cast', '')} · {meta.get('turns', 0)} turns · {meta.get('chars', 0):,} chars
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
