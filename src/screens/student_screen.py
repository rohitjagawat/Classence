import time

import streamlit as st
from PIL import Image
import numpy as np
from src.components.subject_card import subject_card
from src.components.header import header_dashboard
from src.components.footer import footer_dashboard
from src.database.db import get_all_students, create_student,get_student_subjects,get_student_attendance,unenroll_student_to_subject
from src.ui.base_layout import (
    style_background_dashboard,
    style_base_layout
)
from src.pipeline.face_pipeline import (
    predict_attendance,
    get_face_embeddings,
    train_classifier
)
from src.pipeline.voice_pipeline import get_voice_embedding
from src.components.dialog_enroll import enroll_dialog


def student_dashboard():
    student_data = st.session_state.student_data
    student_id = student_data['student_id']
    c1, c2 = st.columns(2, vertical_alignment='center', gap='xxlarge')
    with c1:
        header_dashboard()
    with c2:
        st.subheader(f"""Welcome, {student_data['name']} """)
        if st.button("Logout", type='secondary', key='loginbackbtn', shortcut="control+backspace"):
            st.session_state['is_logged_in'] = False
            del st.session_state.student_data 
            st.rerun()


    st.space()

    c1, c2 =st.columns(2)
    with c1:
        st.header('Your Enrolled Subjects')
    with c2:
        if st.button('Enroll in Subject', type='primary', width='stretch'):
            enroll_dialog()


    st.divider()


    with st.spinner('Loading your enrolled subjects..'):
        subjects = get_student_subjects(student_id)
        logs = get_student_attendance(student_id)

    stats_map = {}

    for log in logs:
        sid = log['subject_id']

        if sid not in stats_map:
            stats_map[sid] = {"total":0, "attended": 0}

        stats_map[sid]['total'] +=1

        if log.get('is_present'):
            stats_map[sid]['attended'] += 1


    st.caption('ATTENDANCE OVERVIEW')
    overview = st.columns(3)
    overview[0].metric('Enrolled subjects', len(subjects))
    overview[1].metric('Classes recorded', len(logs))
    attended = sum(bool(log.get('is_present')) for log in logs)
    overview[2].metric('Attendance rate', f'{100 * attended / len(logs):.0f}%' if logs else '—')
    st.space()
    st.caption("ATTENDANCE OVERVIEW")
    overview = st.columns(3)
    overview[0].metric("Enrolled subjects", len(subjects))
    overview[1].metric("Classes recorded", len(logs))
    attended = sum(bool(log.get("is_present")) for log in logs)
    overview[2].metric("Attendance rate", f"{100 * attended / len(logs):.0f}%" if logs else "—")
    st.space()

    cols = st.columns(2)
    for i, sub_node in enumerate(subjects):
        sub = sub_node['subjects']
        sid = sub['subject_id']


        stats = stats_map.get(sid,{"total":0, "attended": 0} )
        def unenroll_button():
                if st.button("Unenroll from tihs course", type='tertiary', width='stretch', icon=':material/delete_forever:'):
                    unenroll_student_to_subject(student_id, sid)
                    st.toast(f'Unenrolled from {sub['name']} successfully!')
                    st.rerun()

        with cols[i % 2]:

            subject_card(
                name = sub['name'],
                code =sub['subject_code'],
                section = sub['section'],
                stats = [
                    ('📅', 'Total', stats['total']),
                    ('✅', 'Attended', stats['attended']),
                ],
                footer_callback=unenroll_button
            )
    footer_dashboard()



def student_screen():

    style_background_dashboard()
    style_base_layout()

    # Already logged in
    if "student_data" in st.session_state:
        student_dashboard()
        return

    # Header
    c1, c2 = st.columns(
        2,
        vertical_alignment="center",
        gap="xxlarge"
    )

    with c1:
        header_dashboard()

    with c2:
        if st.button(
            "Go back to home",
            type="secondary",
            key="student_login_back",
            shortcut="control+backspace"
        ):
            st.session_state["login_type"] = None
            st.rerun()

    st.header(
        "Login using FaceID",
        text_alignment="center"
    )

    st.space()
    st.space()

    # -----------------------------------------
    # CAMERA
    # -----------------------------------------

    photo_source = st.camera_input(
        "Position your face in the center"
    )

    if not photo_source:
        footer_dashboard()
        return

    # -----------------------------------------
    # PROCESS PHOTO
    # -----------------------------------------

    img = np.array(
        Image.open(photo_source)
    )

    with st.spinner("AI is scanning..."):

        try:

            detected, all_ids, num_faces = predict_attendance(img)

        except Exception as e:

            st.error("Face recognition failed.")
            st.exception(e)
            footer_dashboard()
            return

    # -----------------------------------------
    # FACE VALIDATION
    # -----------------------------------------

    if num_faces == 0:

        st.warning(
            "Face not found. Please position your face clearly."
        )

        footer_dashboard()
        return

    if num_faces > 1:

        st.warning(
            "Multiple faces found. Please make sure only one person is visible."
        )

        footer_dashboard()
        return

    # -----------------------------------------
    # EXISTING STUDENT
    # -----------------------------------------

    if detected:

        student_id = list(
            detected.keys()
        )[0]

        all_students = get_all_students()

        student = next(
            (
                s for s in all_students
                if s["student_id"] == student_id
            ),
            None
        )

        if student:

            st.session_state["is_logged_in"] = True
            st.session_state["user_role"] = "student"
            st.session_state["student_data"] = student

            st.toast(
                f"Welcome Back! {student['name']}"
            )

            time.sleep(1)

            st.rerun()

    # -----------------------------------------
    # NEW STUDENT
    # -----------------------------------------

    else:

        st.info(
            "Face not recognized. You can register as a new student."
        )

        with st.container(border=True):

            st.header("Register New Profile")

            new_name = st.text_input(
                "Enter your name",
                placeholder="E.g. Rohit"
            )

            st.subheader(
                "Optional: Voice Enrollment"
            )

            st.info(
                "Enroll your voice for voice-only attendance."
            )

            audio_data = None

            try:

                audio_data = st.audio_input(
                    "Record a short phrase like: "
                    "I am present, My name is Rohit."
                )

            except Exception as e:

                st.warning(
                    f"Audio recording unavailable: {e}"
                )

            # ---------------------------------
            # CREATE ACCOUNT
            # ---------------------------------

            if st.button(
                "Create Account",
                type="primary"
            ):

                if not new_name.strip():

                    st.warning(
                        "Please enter your name!"
                    )

                else:

                    with st.spinner(
                        "Creating profile..."
                    ):

                        # Extract face embedding again
                        encodings = get_face_embeddings(
                            img
                        )

                        if not encodings:

                            st.error(
                                "Couldn't capture your facial features."
                            )

                        else:

                            face_emb = encodings[0].tolist()

                            # Voice embedding
                            voice_emb = None

                            if audio_data:

                                voice_emb = get_voice_embedding(
                                    audio_data.read()
                                )

                            # Save student
                            response_data = create_student(
                                new_name.strip(),
                                face_embedding=face_emb,
                                voice_embedding=voice_emb
                            )

                            if response_data:

                                st.success(
                                    "Student profile created successfully!"
                                )

                                # Refresh classifier
                                train_classifier()

                                student = response_data[0]

                                st.session_state[
                                    "is_logged_in"
                                ] = True

                                st.session_state[
                                    "user_role"
                                ] = "student"

                                st.session_state[
                                    "student_data"
                                ] = student

                                st.toast(
                                    f"Profile Created! Hi {new_name}!"
                                )

                                time.sleep(1)

                                st.rerun()

                            else:

                                st.error(
                                    "Failed to create student profile."
                                )

    footer_dashboard()