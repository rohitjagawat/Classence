from pathlib import Path

import streamlit as st


def style_base_layout():
    css = Path(__file__).with_name("theme.css").read_text(encoding="utf-8-sig")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def style_background_home():
    pass


def style_background_dashboard():
    pass
