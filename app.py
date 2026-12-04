import streamlit as st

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
