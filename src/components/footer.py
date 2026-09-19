import streamlit as st


def footer_home():
    st.markdown(
        '<div class="classence-footer"><span>classence.</span>'
        '<span>Less administration. More education.</span>'
        '<span>Every presence counts.</span></div>',
        unsafe_allow_html=True,
    )


def footer_dashboard():
    footer_home()