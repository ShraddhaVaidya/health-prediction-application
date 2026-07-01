import streamlit as st
import pandas as pd
from datetime import date
import time

from api import (
    create_patient,
    get_patients,
    update_patient,
    delete_patient
)

st.set_page_config(
    page_title="Health Prediction Application",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 Health Prediction Application")
st.caption("AI-powered patient health prediction using blood test values")

# Load patient data
try:
    patients = get_patients()
except Exception:
    st.error("Cannot connect to backend. Make sure FastAPI is running.")
    st.stop()

# Dashboard Statistics
total_patients = len(patients)

avg_glucose = 0
high_risk = 0

if patients:
    avg_glucose = round(
        sum(p["glucose"] for p in patients) / total_patients,
        2
    )

    for patient in patients:
        if (
            patient["glucose"] > 125
            or patient["cholesterol"] > 239
        ):
            high_risk += 1

st.subheader("📊 Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Patients",
        total_patients
    )

with col2:
    st.metric(
        "Average Glucose",
        avg_glucose
    )

with col3:
    st.metric(
        "High Risk Patients",
        high_risk
    )

st.divider()

tab1, tab2, tab3 = st.tabs(
    [
        "➕ Add Patient",
        "📋 View Patients",
        "✏️ Edit / Delete"
    ]
)

# -----------------------------
# ADD PATIENT
# -----------------------------

with tab1:

    st.subheader("Add New Patient")

    with st.form("patient_form"):

        full_name = st.text_input("Full Name")

        dob = st.date_input(
            "Date of Birth",
            min_value=date(1900, 1, 1),
            max_value=date.today(),
            format = "DD/MM/YYYY"
        )

        email = st.text_input("Email Address")

        glucose = st.number_input(
            "Glucose",
            min_value=0.0,
            step=0.1
        )

        haemoglobin = st.number_input(
            "Haemoglobin",
            min_value=0.0,
            step=0.1
        )

        cholesterol = st.number_input(
            "Cholesterol",
            min_value=0.0,
            step=0.1
        )

        submitted = st.form_submit_button(
            "🩺 Predict & Save"
        )

    if submitted:

        patient = {
            "full_name": full_name,
            "date_of_birth": str(dob),
            "email": email,
            "glucose": glucose,
            "haemoglobin": haemoglobin,
            "cholesterol": cholesterol
        }


        with st.spinner("Generating AI health prediction..."):
            response = create_patient(patient)

        if response.status_code == 200:

            st.success(
                "✅ Patient saved successfully."
            )

            st.subheader("🧠 AI Health Report")

            st.info(
                response.json()["remarks"]
            )
            time.sleep(60)

            st.rerun()



        else:
            try:
                error = response.json()["detail"]

                if isinstance(error, list):
                    error_message = error[0]["msg"]

                    if "email" in error_message.lower():
                        st.error("❌ Invalid email address.")

                    elif "date" in error_message.lower():
                        st.error("❌ Invalid date of birth.")

                    else:
                        st.error(f"❌ {error_message}")

                else:
                    st.error(f"❌ {error}")

            except Exception:
                st.error("❌ Something went wrong.")

# -----------------------------
# VIEW PATIENTS
# -----------------------------

with tab2:

    st.subheader("📋 Patient Records")

    search = st.text_input(
        "🔍 Search Patient by Name",
        placeholder="Enter patient name..."
    )

    filtered_patients = patients

    if search:
        filtered_patients = [
            patient
            for patient in patients
            if search.lower() in patient["full_name"].lower()
        ]

    if filtered_patients:

        df = pd.DataFrame(filtered_patients)

        display_df = df.drop(columns=["remarks"])

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("🧠 AI Health Reports")

        for patient in filtered_patients:

            with st.expander(
                f"{patient['full_name']} ({patient['email']})"
            ):

                st.markdown("### Blood Test Results")

                c1, c2, c3 = st.columns(3)

                c1.metric(
                    "Glucose",
                    patient["glucose"]
                )

                c2.metric(
                    "Haemoglobin",
                    patient["haemoglobin"]
                )

                c3.metric(
                    "Cholesterol",
                    patient["cholesterol"]
                )

                st.markdown("---")

                st.markdown("### AI Health Report")

                st.write(patient["remarks"])

    else:

        st.info("No patient records found.")

# -----------------------------
# EDIT / DELETE PATIENT
# -----------------------------

with tab3:

    st.subheader("✏️ Edit / Delete Patient")

    if not patients:
        st.info("No patients available.")
    else:

        patient_names = {
            f"{p['id']} - {p['full_name']}": p
            for p in patients
        }

        selected = st.selectbox(
            "Select Patient",
            list(patient_names.keys())
        )

        patient = patient_names[selected]

        with st.form("edit_form"):

            full_name = st.text_input(
                "Full Name",
                value=patient["full_name"]
            )

            dob = st.date_input(
                "Date of Birth",
                value=pd.to_datetime(
                    patient["date_of_birth"]
                ).date(),
                min_value=date(1900, 1, 1),
                max_value=date.today(),
                format = "DD/MM/YYYY"
            )

            email = st.text_input(
                "Email",
                value=patient["email"]
            )

            glucose = st.number_input(
                "Glucose",
                value=float(patient["glucose"]),
                min_value=0.0,
                step=0.1
            )

            haemoglobin = st.number_input(
                "Haemoglobin",
                value=float(patient["haemoglobin"]),
                min_value=0.0,
                step=0.1
            )

            cholesterol = st.number_input(
                "Cholesterol",
                value=float(patient["cholesterol"]),
                min_value=0.0,
                step=0.1
            )

            col1, col2 = st.columns(2)

            update_clicked = col1.form_submit_button(
                "💾 Update Patient"
            )

            delete_clicked = col2.form_submit_button(
                "🗑 Delete Patient"
            )

        if update_clicked:

            data = {
                "full_name": full_name,
                "date_of_birth": str(dob),
                "email": email,
                "glucose": glucose,
                "haemoglobin": haemoglobin,
                "cholesterol": cholesterol
            }

            response = update_patient(
                patient["id"],
                data
            )

            if response.status_code == 200:

                st.success(
                    "✅ Patient updated successfully."
                )

                time.sleep(2)

                st.rerun()

            else:

                try:
                    st.error(
                        response.json()["detail"]
                    )

                except Exception:

                    st.error(
                        "Failed to update patient."
                    )

        if delete_clicked:

            response = delete_patient(
                patient["id"]
            )

            if response.status_code == 200:

                st.success(
                    "✅ Patient deleted successfully."
                )

                time.sleep(2)

                st.rerun()

            else:

                st.error(
                    "Failed to delete patient."
                )
