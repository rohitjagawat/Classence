import streamlit as st

from src.components.footer import footer_home
from src.components.header import header_home
from src.ui.base_layout import style_background_home, style_base_layout

# Optimized remote photographs keep the project small.
PHOTOS = {
    "classroom": "https://images.unsplash.com/photo-1758270705067-0d7edee57af0?auto=format&fit=crop&w=1600&q=85",
    "student": "https://images.unsplash.com/photo-1760351561007-526f5353cc76?auto=format&fit=crop&w=800&q=80",
    "teacher": "https://images.unsplash.com/photo-1745571479595-8e198f251c95?auto=format&fit=crop&w=800&q=80",
}


def home_screen():
    style_base_layout()
    style_background_home()
    header_home()
    st.markdown(
        '<section class="photo-hero">'
        f'<img class="hero-photo" src="{PHOTOS["classroom"]}" '
        'alt="University students learning together in a lecture hall" fetchpriority="high">'
        '<div class="hero-shade"></div><div class="hero-content">'
        '<div class="hero-kicker"><span></span> INTELLIGENT CLASSROOM ATTENDANCE</div>'
        '<h1>Be present.<br>Make it <em>count.</em></h1>'
        '<p>More time for the moments that matter. Bring face recognition, '
        'voice attendance, and your classroom records together.</p>'
        '<a class="hero-link" href="#choose-portal" target="_self">Find your workspace <span>&#8599;</span></a>'
        '</div><div class="hero-note"><span class="note-symbol">&#10003;</span>'
        '<div><strong>Presence made simple.</strong><span>Capture. Review. Record.</span></div></div>'
        '<div class="hero-index">CLASSENCE &nbsp; / &nbsp; THE CONNECTED CLASSROOM</div></section>'
        '<div class="capability-bar"><span>Built around your classroom</span>'
        '<strong>Face recognition</strong><strong>Voice identification</strong>'
        '<strong>Subject-wise records</strong></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="section-intro" id="choose-portal"><span class="eyebrow">TWO ROLES. ONE CONNECTED SPACE.</span>'
        '<h2>Your next class starts here.</h2><p>A thoughtful workspace for every side of the classroom.</p></div>',
        unsafe_allow_html=True,
    )
    columns = st.columns(2, gap="large")
    portals = (
        ("student", "01", "For students", "Your presence. Your progress.",
         "Sign in with your face, join your subjects, and keep your attendance in view.",
         "Face login / Easy enrollment / Attendance history", "Students studying together with a laptop"),
        ("teacher", "02", "For teachers", "Less admin. More teaching.",
         "Capture classroom photos or voices, review attendance, and organize every subject.",
         "Photo & voice attendance / Subject management", "Teacher seated in a classroom"),
    )
    for column, (role, number, label, title, description, features, alt) in zip(columns, portals):
        with column:
            with st.container(border=True, key=f"portal_{role}"):
                st.markdown(
                    '<div class="portal-photo-wrap">'
                    f'<img src="{PHOTOS[role]}" alt="{alt}" loading="lazy">'
                    f'<span class="photo-label">{label}</span><span class="photo-number">{number}</span></div>'
                    f'<div class="portal-copy"><h3>{title}</h3><p>{description}</p></div>'
                    f'<div class="portal-features">{features}</div>',
                    unsafe_allow_html=True,
                )
                if st.button(
                    f"Enter {role} portal", type="primary" if role == "teacher" else "secondary",
                    icon=":material/arrow_forward:", icon_position="right", width="stretch", key=f"home_{role}",
                ):
                    st.session_state["login_type"] = role
                    st.rerun()
    st.markdown(
        '<section class="recognition-panel"><div class="recognition-intro">'
        '<span class="eyebrow">NATURALLY CONNECTED</span><h2>A familiar classroom.<br>A smarter roll call.</h2>'
        '<p>Choose how you capture attendance. Keep the same simple path from recognition to records.</p></div>'
        '<div class="feature-grid"><div><span class="feature-icon">&#9678;</span>'
        '<h3>A face in the frame.</h3><p>Recognize enrolled students from classroom photos.</p></div>'
        '<div><span class="feature-icon waveform" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span>'
        '<h3>A voice in the room.</h3><p>Match classroom recordings with registered voice profiles.</p></div>'
        '<div><span class="feature-icon">&#10003;</span><h3>A record you review.</h3>'
        '<p>Check the results before confirming and saving attendance.</p></div></div></section>',
        unsafe_allow_html=True,
    )
    footer_home()