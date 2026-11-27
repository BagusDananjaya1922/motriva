"""Application layer: jembatan antara UI, basis pengetahuan, dan mesin inferensi."""

from collections import Counter
from datetime import datetime

import streamlit as st

from knowledge_base import (
    get_categories,
    get_all_symptoms,
    get_records_by_symptoms,
)
from inference_engine import run_forward_chaining


@st.cache_data(show_spinner=False)
def load_knowledge():
    """Muat seluruh basis pengetahuan."""
    categories = get_categories()
    symptoms = get_all_symptoms()
    records = get_records_by_symptoms(symptoms)
    counts = dict(Counter(record["category"] for record in records))

    return {
        "categories": categories,
        "symptoms": symptoms,
        "records": records,
        "category_counts": counts,
    }


def run_diagnosis(symptoms):
    """Jalankan forward chaining dan buat entri riwayat."""
    result = run_forward_chaining(symptoms)

    entry = {
        "time": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "symptoms": list(symptoms),
        "candidate_count": len(result["candidates"]),
        "message": result["message"],
        "candidates": result["candidates"],
        "trace": result["trace"],
    }

    return result, entry


def build_report(history):
    """Susun struktur laporan JSON."""
    return {
        "application": "MOTRIVA",
        "generated_at": datetime.now().isoformat(),
        "diagnosis_history": history,
    }
