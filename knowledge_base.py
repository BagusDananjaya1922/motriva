import json
from pathlib import Path


# Lokasi dataset berdasarkan lokasi file proyek
DATASET_PATH = Path(__file__).parent / "data" / "automotive_faults.json"


def load_knowledge_base():
    """Membaca dataset dan memvalidasi struktur dasarnya."""

    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Dataset tidak ditemukan: {DATASET_PATH}"
        )

    with DATASET_PATH.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("Format dataset harus berupa list JSON.")

    required_fields = [
        "category",
        "subcategory",
        "symptoms",
        "diagnosis_steps"
    ]

    for index, record in enumerate(data, start=1):
        for field in required_fields:
            if field not in record or not record[field]:
                raise ValueError(
                    f"Record {index} memiliki field kosong: {field}"
                )

    return data


def get_categories():
    """Mengambil daftar kategori kerusakan yang unik."""

    data = load_knowledge_base()

    return sorted({
        record["category"]
        for record in data
    })


def get_all_symptoms():
    """Mengambil seluruh gejala unik dari dataset."""

    data = load_knowledge_base()
    symptoms = set()

    for record in data:
        for symptom in record["symptoms"]:
            symptoms.add(symptom)

    return sorted(symptoms)


def get_all_components():
    """Mengambil daftar nama komponen yang unik."""

    data = load_knowledge_base()

    return sorted({
        record["subcategory"]
        for record in data
    })


def get_records_by_symptoms(selected_symptoms):
    """
    Mencari record yang memiliki kecocokan gejala.

    Pencocokan dilakukan berdasarkan teks gejala
    yang sama setelah dinormalisasi.
    """

    data = load_knowledge_base()

    selected = {
        symptom.strip().casefold()
        for symptom in selected_symptoms
        if symptom.strip()
    }

    if not selected:
        return []

    matching_records = []

    for index, record in enumerate(data, start=1):
        record_symptoms = {
            symptom.strip().casefold()
            for symptom in record["symptoms"]
        }

        matched = selected.intersection(record_symptoms)

        if matched:
            matching_records.append({
                "record_id": index,
                "category": record["category"],
                "component": record["subcategory"],
                "symptoms": record["symptoms"],
                "matched_symptoms": sorted(matched),
                "diagnosis_steps": record["diagnosis_steps"]
            })

    return matching_records
