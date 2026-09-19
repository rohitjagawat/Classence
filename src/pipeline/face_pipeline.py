import dlib
import numpy as np
import face_recognition_models
from sklearn.svm import SVC
import streamlit as st

from src.database.db import get_all_students


# --------------------------------------------------
# LOAD DLIB MODELS
# --------------------------------------------------

@st.cache_resource
def load_dlib_models():

    detector = dlib.get_frontal_face_detector()

    st.write("Loading face landmark model...")

    sp = dlib.shape_predictor(
        face_recognition_models.pose_predictor_model_location()
    )

    st.write("Loading face recognition model...")

    facerec = dlib.face_recognition_model_v1(
        face_recognition_models.face_recognition_model_location()
    )

    return detector, sp, facerec


# --------------------------------------------------
# GENERATE FACE EMBEDDING
# --------------------------------------------------

def get_face_embeddings(image_np):

    detector, sp, facerec = load_dlib_models()

    # Detect faces
    faces = detector(image_np, 1)

    encodings = []

    for face in faces:

        shape = sp(image_np, face)

        face_descriptor = facerec.compute_face_descriptor(
            image_np,
            shape,
            1
        )

        encodings.append(
            np.array(face_descriptor)
        )

    return encodings


# --------------------------------------------------
# TRAIN SVM MODEL
# --------------------------------------------------

def get_trained_model():
    X = []
    Y = []

    st.write("📡 Fetching students from database...")

    student_db = get_all_students()

    st.write(f"📚 Students found: {len(student_db)}")

    if not student_db:
        return None

    for student in student_db:

        embedding = student.get("face_embedding")

        if embedding:
            X.append(np.array(embedding))
            Y.append(student.get("student_id"))

    st.write(f"🧠 Face embeddings found: {len(X)}")

    if len(X) == 0:
        return None

    # Only one student
    if len(set(Y)) == 1:
        return {
            "clf": None,
            "X": X,
            "Y": Y
        }

    clf = SVC(
        kernel="linear",
        probability=True,
        class_weight="balanced"
    )

    clf.fit(X, Y)

    return {
        "clf": clf,
        "X": X,
        "Y": Y
    }

# --------------------------------------------------
# TRAIN / REFRESH CLASSIFIER
# --------------------------------------------------

def train_classifier():

    # Clear cached resources
    st.cache_resource.clear()

    model_data = get_trained_model()

    return bool(model_data)


# --------------------------------------------------
# PREDICT ATTENDANCE
# --------------------------------------------------

def predict_attendance(class_image_np):

    # ----------------------------------------------
    # STEP 1: Extract face embeddings
    # ----------------------------------------------

    encodings = get_face_embeddings(class_image_np)

    detected_student = {}

    # No face detected
    if not encodings:
        return detected_student, [], 0

    # ----------------------------------------------
    # STEP 2: Load trained model
    # ----------------------------------------------

    model_data = get_trained_model()

    if not model_data:

        return (
            detected_student,
            [],
            len(encodings)
        )

    clf = model_data["clf"]
    X_train = model_data["X"]
    Y_train = model_data["Y"]

    all_students = sorted(
        list(set(Y_train))
    )

    # ----------------------------------------------
    # STEP 3: Match each detected face
    # ----------------------------------------------

    for encoding in encodings:

        # If multiple students exist,
        # use SVM classifier
        if len(all_students) >= 2:

            predicted_id = clf.predict(
                [encoding]
            )[0]

        else:

            # Only one student in database
            predicted_id = all_students[0]

        # ------------------------------------------
        # Find student's stored embedding
        # ------------------------------------------

        student_index = Y_train.index(
            predicted_id
        )

        student_embedding = X_train[
            student_index
        ]

        # ------------------------------------------
        # Calculate distance
        # ------------------------------------------

        best_match_score = np.linalg.norm(
            student_embedding - encoding
        )

        resemblance_threshold = 0.5

        if best_match_score <= resemblance_threshold:

            detected_student[
                predicted_id
            ] = True

    return (
        detected_student,
        all_students,
        len(encodings)
    )