import streamlit as st
from datetime import date

from extractor import extract_text_from_pdf
from services.ai_service import analyze_report
from utils.parser import extract_lab_values
from utils.table import create_status_table

from db.database import (
    init_db,
    add_patient,
    get_patients,
    save_report,
    get_history,
)

from utils.trends import plot_trend


# -------------------------
# INIT DB
# -------------------------
init_db()

st.set_page_config(layout="wide")
st.title("🩺 Health Insights Agent")


# ======================================================
# SIDEBAR → PATIENT MANAGEMENT
# ======================================================
st.sidebar.header("👤 Patient Management")

name = st.sidebar.text_input("Name")
age = st.sidebar.number_input("Age", 1, 120)
gender = st.sidebar.selectbox("Gender", ["Male", "Female"])

if st.sidebar.button("➕ Add Patient"):
    if name:
        add_patient(name, age, gender)
        st.sidebar.success("Patient added")
        st.rerun()
    else:
        st.sidebar.warning("Enter patient name")


patients = get_patients()

if patients.empty:
    st.warning("Add a patient first from sidebar")
    st.stop()


# ✅ Show ID to avoid collision
patients["label"] = patients["id"].astype(str) + " - " + patients["name"]

selected = st.sidebar.selectbox("Select Patient", patients["label"])

patient_id = int(selected.split(" - ")[0])


# ======================================================
# REPORT UPLOAD SECTION
# ======================================================
st.header("📄 Upload New Report")

uploaded_file = st.file_uploader("Upload Lab Report (PDF)", type=["pdf"])

if uploaded_file:

    # ✅ Date tied to THIS report only
    report_date = st.date_input("📅 Select Report Date", value=date.today())

    text = extract_text_from_pdf(uploaded_file)

    st.text_area("Extracted Text", text, height=200)

    if st.button("🧠 Analyze & Save Report"):

        # -------------------------
        # Structured extraction
        # -------------------------
        lab_values = extract_lab_values(text)

        st.subheader("🔬 Detected Lab Values")
        st.json(lab_values)

        table = create_status_table(lab_values)
        st.subheader("📊 Lab Status Table")
        st.dataframe(table, use_container_width=True)

        # -------------------------
        # AI explanation
        # -------------------------
        result = analyze_report(text)

        st.subheader("🧾 Health Insights")
        st.write(result)

        # -------------------------
        # SAVE TO DB
        # -------------------------
        save_report(patient_id, lab_values, text, str(report_date))

        st.success("✅ Report saved successfully!")


# ======================================================
# HISTORY + TRENDS
# ======================================================
st.header("📈 Patient History & Trends")

history = get_history(patient_id)

if history.empty:
    st.info("No reports saved yet for this patient")
else:
    st.subheader("🗂 History Table")
    st.dataframe(history, use_container_width=True)

    st.subheader("📉 Trend Chart")

    test = st.selectbox("Select Test", history["test_name"].unique())

    fig = plot_trend(history, test)

    if fig:
        st.pyplot(fig)
