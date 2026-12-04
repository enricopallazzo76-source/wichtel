import streamlit as st

st.set_page_config(page_title="wichtel")

if "page" not in st.session_state:
    st.session_state["page"] = "home"


def go_to_more():
    st.session_state["page"] = "more"


if st.session_state["page"] == "home":
    st.button("turn key", on_click=go_to_more)
else:
    st.write("more to follow")
