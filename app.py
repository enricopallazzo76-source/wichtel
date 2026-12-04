from pathlib import Path

import streamlit as st

IMAGE_PATH = Path(__file__).parent / "images" / "IMG_8379.jpg"

st.set_page_config(page_title="wichtel", layout="centered")

# Center content vertically and horizontally
st.markdown(
    """
    <style>
    .block-container {
        min-height: 90vh;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }
    div[data-testid="stButton"] {
        display: flex;
        justify-content: center;
    }
    div[data-testid="stButton"] button {
        padding: 1.5rem 2.5rem;
    }
    div[data-testid="stButton"] button p {
        font-size: 1.8rem;
    }
    div[data-testid="stImage"] {
        display: flex;
        justify-content: center;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "page" not in st.session_state:
    st.session_state["page"] = "home"


def go_to_image():
    st.session_state["page"] = "image"


if st.session_state["page"] == "home":
    st.button("💋 Kiss me Darling", on_click=go_to_image)
else:
    st.image(str(IMAGE_PATH))
