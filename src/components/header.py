import streamlit as st


def _brand(caption):
    st.markdown(
        '<div class="brand">'
        '<span class="brand-mark" aria-hidden="true">c<span></span></span>'
        '<div><div class="brand-name">classence<span>.</span></div>'
        f'<div class="brand-caption">{caption}</div></div></div>',
        unsafe_allow_html=True,
    )


def header_home():
    _brand("EVERY PRESENCE COUNTS")


def header_dashboard():
    _brand("YOUR CLASSROOM WORKSPACE")
