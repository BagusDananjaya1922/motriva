
"""Session state dan navigasi."""
import streamlit as st

DEFAULTS = {
    "diagnosis_history": [],
    "last_result": None,
    "last_symptoms": [],
    "page_navigation": "Dashboard",
}


def init_state():
    for key, value in DEFAULTS.items():
        if key not in st.session_state:
            st.session_state[key] = value


def go_to_diagnosis():
    st.session_state.page_navigation = "Diagnosis"


def store_diagnosis(symptoms, result, entry):
    st.session_state.last_result = result
    st.session_state.last_symptoms = list(symptoms)
    st.session_state.diagnosis_history.insert(0, entry)
