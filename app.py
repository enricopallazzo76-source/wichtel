import streamlit as st

st.set_page_config(page_title="wichtel", layout="centered")

# Center content vertically and horizontally
st.markdown(
    """
    <style>
    /* Full-height page; everything centered both ways */
    [data-testid="stMainBlockContainer"] {
        min-height: 100vh !important;
        min-height: 100dvh !important;
        display: flex !important;
        flex-direction: column !important;
        justify-content: center !important;
        align-items: center !important;
        padding: 1rem !important;
    }
    [data-testid="stVerticalBlock"] {
        width: 100% !important;
        align-items: center !important;
        justify-content: center !important;
    }
    [data-testid="stElementContainer"] {
        width: auto !important;
        max-width: 100% !important;
        display: flex !important;
        justify-content: center !important;
    }
    [data-testid="stButton"] {
        display: flex !important;
        justify-content: center !important;
    }
    [data-testid="stButton"] button {
        padding: 1.25rem 2rem !important;
        max-width: 100% !important;
    }
    [data-testid="stButton"] button p {
        font-size: clamp(1.25rem, 5vw, 1.8rem) !important;
        white-space: nowrap;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "page" not in st.session_state:
    st.session_state["page"] = "home"


def go_to_more():
    st.session_state["page"] = "more"


if st.session_state["page"] == "home":
    st.button("💋 Kiss me Darling", on_click=go_to_more)
else:
    st.markdown("<h3 style='text-align: center;'>more to follow</h3>", unsafe_allow_html=True)
