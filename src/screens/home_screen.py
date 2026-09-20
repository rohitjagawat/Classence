import streamlit as st

from src.components.footer import footer_home
from src.components.header import header_home
from src.ui.base_layout import style_background_home, style_base_layout


HOME_STYLE = """
<style>
.st-key-classence_home {
    max-width: 900px;
    margin: 0 auto;
}

.workspace-welcome {
    padding: 28px 0 22px;
}

.workspace-welcome h1 {
    font-size: clamp(30px, 4vw, 44px) !important;
    line-height: 1.15 !important;
    margin: 10px 0 !important;
}

.workspace-welcome p {
    color: #60716a;
    font-size: 15px;
}

.workspace-symbol {
    display: inline-grid;
    place-items: center;
    width: 48px;
    height: 48px;
    margin-bottom: 20px;
    border-radius: 14px;
    background: #edf2e7;
    color: #235b47;
    font-size: 25px;
}

.st-key-classence_home .portal-copy h2 {
    font-size: 25px !important;
}

.st-key-classence_home .portal-copy p {
    color: #60716a;
    font-size: 14px;
    min-height: 70px;
}

.workspace-hint {
    color: #60716a;
    font-size: 12px;
    margin: 18px 0 0;
}

@media (max-width: 640px) {
    .workspace-welcome {
        padding-top: 12px;
    }

    .st-key-classence_home .portal-copy p {
        min-height: auto;
    }
}
</style>
"""


def home_screen():
    style_base_layout()
    style_background_home()

    st.markdown(HOME_STYLE, unsafe_allow_html=True)

    with st.container(key="classence_home"):
        header_home()

        st.markdown(
            '<div class="workspace-welcome">'
            '<span class="eyebrow">YOUR CLASSROOM WORKSPACE</span>'
            '<h1>Welcome to Classence.</h1>'
            '<p>Choose your portal to sign in or create your profile.</p>'
            '</div>',
            unsafe_allow_html=True,
        )

        columns = st.columns(2, gap="large")

        portals = (
            (
                "student",
                "&#9678;",
                "Student portal",
                "Sign in with your face, join your subjects, "
                "and view your attendance.",
                "Continue as student",
                "secondary",
            ),
            (
                "teacher",
                "&#9638;",
                "Teacher portal",
                "Manage your subjects, take attendance, "
                "and review your class records.",
                "Continue as teacher",
                "primary",
            ),
        )

        for column, portal in zip(columns, portals):
            role, symbol, title, description, label, kind = portal

            with column:
                with st.container(border=True, key=f"portal_{role}"):
                    st.markdown(
                        '<span class="workspace-symbol" aria-hidden="true">'
                        f'{symbol}</span>'
                        f'<div class="portal-copy"><h2>{title}</h2>'
                        f'<p>{description}</p></div>',
                        unsafe_allow_html=True,
                    )

                    if st.button(
                        label,
                        key=f"home_{role}",
                        type=kind,
                        icon=":material/arrow_forward:",
                        icon_position="right",
                        width="stretch",
                    ):
                        st.session_state["login_type"] = role
                        st.rerun()

        st.markdown(
            '<p class="workspace-hint">'
            'New here? Open your portal to get started.'
            '</p>',
            unsafe_allow_html=True,
        )

        footer_home()