import base64
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

import programme

st.set_page_config(page_title="Einladung Nürburgring Classic", layout="centered")

# Full-screen stage: no Streamlit padding, header or footer, and the iframe
# that holds the experience fills the whole viewport.
st.markdown(
    """
    <style>
    header, footer, [data-testid="stToolbar"] { display: none !important; }
    [data-testid="stVerticalBlock"] { gap: 0 !important; }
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

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
PAGE_DIR = ROOT / "page"

MIME = {
    ".jpg": "image/jpeg",
    ".webp": "image/webp",
    ".svg": "image/svg+xml",
    ".woff2": "font/woff2",
}


def b64(path: Path) -> str:
    return base64.b64encode(path.read_bytes()).decode()


def data_uri(path: Path) -> str:
    # Everything is embedded: Streamlit's static serving sends mp4/svg with the
    # wrong content type, and a single self-contained page is the most robust.
    return f"data:{MIME[path.suffix]};base64,{b64(path)}"


@st.cache_data
def build_page() -> str:
    css = (PAGE_DIR / "style.css").read_text()
    for key, name in {
        "F_BARLOW_500": "barlow-500.woff2",
        "F_BARLOW_600": "barlow-600.woff2",
        "F_BARLOW_700": "barlow-700.woff2",
        "F_ROBOTO_400": "roboto-400.woff2",
        "F_ROBOTO_500": "roboto-500.woff2",
    }.items():
        css = css.replace(f"%%{key}%%", data_uri(ASSETS / "fonts" / name))

    js = (
        (PAGE_DIR / "script.js")
        .read_text()
        .replace("%%VIDEO%%", b64(ASSETS / "ignition.mp4"))
        .replace("%%ROUTE_VIDEO%%", b64(ASSETS / "anreise.mp4"))
    )

    html = (PAGE_DIR / "template.html").read_text()
    values = {
        "POSTER": data_uri(ASSETS / "ignition_poster.jpg"),
        "LOGO": data_uri(ASSETS / "nc-logo.svg"),
        "HERO": data_uri(ASSETS / "img" / "hero-end.jpg"),
        "ESCORT": data_uri(ASSETS / "img" / "escort-sunset.jpg"),
        "ANREISE": data_uri(ASSETS / "img" / "anreise.jpg"),
        "PITLANE": data_uri(ASSETS / "img" / "pitlane.jpg"),
        "BMW": data_uri(ASSETS / "img" / "bmw-m3.webp"),
        "PROGRAMME": programme.render(),
        "STAND": programme.STAND,
        "SOURCE": programme.SOURCE_URL,
    }
    for key, value in values.items():
        html = html.replace(f"%%{key}%%", value)
    # CSS and JS last, so their content is never scanned for placeholders.
    return html.replace("%%CSS%%", css).replace("%%JS%%", js)


components.html(build_page(), height=720, scrolling=True)
