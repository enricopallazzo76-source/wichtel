import base64
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="wichtel", layout="centered")

# Full-screen, edge-to-edge stage: no Streamlit padding, header or footer,
# and the iframe that holds the experience fills the whole viewport.
st.markdown(
    """
    <style>
    header, footer, [data-testid="stToolbar"] { display: none !important; }
    [data-testid="stMainBlockContainer"] {
        padding: 0 !important;
        max-width: 100% !important;
    }
    iframe {
        height: 100vh !important;
        height: 100dvh !important;
        display: block;
        border: 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Streamlit's static serving sends mp4 as text/plain, so the video is embedded
# in the page (about 2 MB) and turned into a Blob with the right type in the browser.
ASSETS = Path(__file__).parent / "assets"


@st.cache_data
def b64(name: str) -> str:
    return base64.b64encode((ASSETS / name).read_bytes()).decode()


VIDEO_B64 = b64("ignition.mp4")
POSTER_B64 = b64("ignition_poster.jpg")

PAGE = f"""
<!doctype html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  html, body {{
    margin: 0; height: 100%; background: #000; overflow: hidden;
    font-family: Georgia, 'Times New Roman', serif; color: #f3e9d2;
    -webkit-tap-highlight-color: transparent;
  }}
  #stage {{
    position: relative; width: 100%; height: 100%;
    display: flex; align-items: center; justify-content: center;
  }}
  video {{
    width: 100%; height: 100%; object-fit: cover; display: block; background: #000;
  }}
  #start {{
    position: absolute; inset: 0; display: flex; align-items: flex-end;
    justify-content: center; padding-bottom: 12vh; cursor: pointer;
    background: linear-gradient(to top, rgba(0,0,0,.55), rgba(0,0,0,0) 45%);
    transition: opacity .6s ease;
  }}
  #start span {{
    font-size: clamp(1.1rem, 4.5vw, 1.7rem); letter-spacing: .12em;
    text-transform: uppercase; padding: .9rem 1.6rem;
    border: 1px solid rgba(243,233,210,.7); border-radius: 999px;
    background: rgba(0,0,0,.35); animation: pulse 2.2s ease-in-out infinite;
  }}
  @keyframes pulse {{ 50% {{ opacity: .45; }} }}
  #reveal {{
    position: absolute; inset: 0; display: flex; align-items: center;
    justify-content: center; text-align: center; opacity: 0; pointer-events: none;
    background: rgba(0,0,0,.55); transition: opacity 1.6s ease;
  }}
  #reveal h3 {{ font-weight: normal; font-size: clamp(1.4rem, 6vw, 2.4rem); margin: 0; }}
  .hidden {{ opacity: 0 !important; pointer-events: none !important; }}
  .shown {{ opacity: 1 !important; }}
</style>
</head>
<body>
<div id="stage">
  <video id="v" poster="data:image/jpeg;base64,{POSTER_B64}" playsinline preload="auto"></video>
  <div id="start"><span>Turn the key</span></div>
  <div id="reveal"><h3>more to follow</h3></div>
</div>
<script>
  const v = document.getElementById('v');
  const start = document.getElementById('start');
  const reveal = document.getElementById('reveal');
  let played = false;

  // Decode the embedded video into a Blob so it plays with a proper video/mp4 type.
  const bin = atob("{VIDEO_B64}");
  const bytes = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
  v.src = URL.createObjectURL(new Blob([bytes], {{ type: 'video/mp4' }}));

  function go() {{
    if (played) return;
    played = true;
    start.classList.add('hidden');
    v.muted = false;   // allowed: this runs inside a tap
    v.volume = 1.0;
    v.play().catch(() => {{
      // Fallback if the browser refuses sound: play silently instead.
      v.muted = true;
      v.play();
    }});
  }}

  start.addEventListener('click', go);
  v.addEventListener('click', go);
  // Stay on the last frame (key turned, engine running), then fade in the reveal.
  v.addEventListener('ended', () => setTimeout(() => reveal.classList.add('shown'), 800));
</script>
</body>
</html>
"""

components.html(PAGE, height=720)
