from pathlib import Path

import streamlit as st


def style_base_layout():
    css = Path(__file__).with_name("theme.css").read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def style_background_home():
    st.markdown("<style>.stApp {background: #f5f5ef;}</style>", unsafe_allow_html=True)


def style_background_dashboard():
    st.markdown("<style>.stApp {background: #f7f8f4;}</style>", unsafe_allow_html=True)