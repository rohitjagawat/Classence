from html import escape

import streamlit as st


def subject_card(name, code, section, stats=None, footer_callback=None):
    def safe(value):
        return escape(str(value))

    with st.container(border=True):
        st.markdown(
            '<div class="subject-heading"><span class="eyebrow">SUBJECT</span>'
            f'<h3>{safe(name)}</h3><div class="subject-meta">'
            f'<span class="subject-code">{safe(code)}</span>'
            f'<span>Section {safe(section)}</span></div></div>',
            unsafe_allow_html=True,
        )
        if stats:
            items = "".join(
                '<div class="subject-stat">'
                f'<strong>{safe(value)}</strong><span>{safe(icon)} {safe(label)}</span>'
                '</div>'
                for icon, label, value in stats
            )
            st.markdown(
                f'<div class="subject-stats">{items}</div>',
                unsafe_allow_html=True,
            )
        if footer_callback:
            footer_callback()
