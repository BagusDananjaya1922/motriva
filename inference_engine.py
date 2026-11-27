from knowledge_base import load_knowledge_base


def normalize(text):
    """Menyeragamkan teks agar mudah dibandingkan."""
    return text.strip().casefold()


def run_forward_chaining(selected_symptoms, examination_answers=None):
    """
    Mesin Forward Chaining AutoExpert AI.

    Fakta awal: gejala yang dipilih pengguna.
    Aturan: gejala cocok dengan record menghasilkan kandidat komponen.
    """

    if examination_answers is None:
        examination_answers = {}

    data = load_knowledge_base()

    # 1. Menyiapkan fakta awal
    facts = {
        normalize(symptom)
        for symptom in selected_symptoms
        if isinstance(symptom, str) and symptom.strip()
    }

    if not facts:
        return {
            "candidates": [],
            "facts": [],
            "trace": [],
            "message": "Silakan pilih minimal satu gejala."
        }

    trace = []
    candidates = []

    # 2. Mencocokkan fakta dengan aturan dalam dataset
    for record_id, record in enumerate(data, start=1):
        record_symptoms = {
            normalize(symptom)
            for symptom in record["symptoms"]
        }

        matched = facts.intersection(record_symptoms)

        if matched:
            candidate_fact = f"candidate:{record_id}"
            facts.add(candidate_fact)

            matched_original = [
                symptom
                for symptom in record["symptoms"]
                if normalize(symptom) in matched
            ]

            match_ratio = len(matched) / len(record_symptoms)

            # 3. Menyiapkan langkah pemeriksaan
            examinations = []

            for step_index, step in enumerate(record["diagnosis_steps"]):
                answer_key = f"{record_id}:{step_index}"
                answer = examination_answers.get(answer_key)

                valid_answer = (
                    answer if answer in step["result"] else None
                )

                if valid_answer:
                    facts.add(
                        f"inspection:{record_id}:{step_index}:"
                        f"{normalize(valid_answer)}"
                    )

                examinations.append({
                    "step_index": step_index,
                    "step": step["step"],
                    "options": step["result"],
                    "answer": valid_answer
                })

            candidates.append({
                "record_id": record_id,
                "category": record["category"],
                "component": record["subcategory"],
                "symptoms": record["symptoms"],
                "matched_symptoms": matched_original,
                "matched_count": len(matched),
                "total_symptoms": len(record_symptoms),
                "match_ratio": round(match_ratio * 100, 1),
                "examinations": examinations
            })

            trace.append(
                f"Aturan {record_id}: gejala cocok dengan "
                f"{record['subcategory']}. "
                "Kandidat komponen berhasil ditambahkan."
            )

    # 4. Mengurutkan kandidat berdasarkan kecocokan gejala
    candidates.sort(
        key=lambda item: (
            item["match_ratio"],
            item["matched_count"]
        ),
        reverse=True
    )

    if candidates:
        message = (
            f"Ditemukan {len(candidates)} kandidat komponen "
            "berdasarkan gejala."
        )
    else:
        message = (
            "Belum ditemukan kandidat komponen yang cocok "
            "dengan gejala."
        )

    return {
        "candidates": candidates,
        "facts": sorted(facts),
        "trace": trace,
        "message": message
    }
