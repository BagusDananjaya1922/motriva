"""Enam halaman MOTRIVA. Hanya tampilan: data datang dari `kb` dan `services`."""
import json

import streamlit as st

from services import build_report, run_diagnosis
from ui.components import (
    DATASET,
    candidate_rows,
    category_bars,
    chips,
    e,
    gauge,
    metric_item,
    page_header,
    render,
    render_candidate,
    render_footer,
    section,
    show_table,
    step_heading,
    to_pct,
    use_hero_image,
)
from ui.state import go_to_diagnosis, store_diagnosis


# =====================================================
# DASHBOARD
# =====================================================

def render_dashboard(kb):
    history = st.session_state.diagnosis_history
    use_hero_image("hero")

    hero, last = st.columns([2.1, 1], gap="medium")

    with hero:
        render(
            f"""
            <div class="hero-card">
                <div class="hero-title">Understand<br>your vehicle.</div>
                <div class="hero-sub">
                    A knowledge-based diagnostic system that helps identify
                    potential vehicle components through symptom analysis
                    and rule-based reasoning.
                </div>
                <div class="hero-meta">
                    <span>Forward chaining</span>
                    <span>{len(kb["records"])} knowledge records</span>
                    <span>Dataset licensed CC BY 4.0</span>
                </div>
            </div>
            """
        )

    with last:
        top = None
        count = 0
        if history and history[0]["candidates"]:
            candidates = history[0]["candidates"]
            top = max(candidates, key=lambda c: to_pct(c["match_ratio"]))
            count = len(candidates)

        name = e(top["component"]) if top else "No analysis yet"
        note = (
            f"Best match from {count} candidate component(s)."
            if top else "Run a diagnosis to see the best match here."
        )
        render(
            f"""
            <div class="card side-card">
                <div class="card-title">Last analysis</div>
                {gauge(top["match_ratio"] if top else None, 150)}
                <div>
                    <div class="side-name">{name}</div>
                    <div class="muted">{e(note)}</div>
                </div>
            </div>
            """
        )

    st.write("")
    cols = st.columns(4, gap="medium")
    with cols[0]:
        metric_item("Knowledge categories", len(kb["categories"]))
    with cols[1]:
        metric_item("Available symptoms", len(kb["symptoms"]))
    with cols[2]:
        metric_item("Knowledge records", len(kb["records"]))
    with cols[3]:
        metric_item("Diagnosis sessions", len(history))

    main, side = st.columns([1.25, 0.75], gap="large")

    with main:
        section(
            "Knowledge distribution",
            "Jumlah record pengetahuan pada setiap kategori.",
        )
        category_bars(kb["category_counts"])

    with side:
        section("Quick diagnosis")
        st.markdown(
            '<p class="section-note">Start a diagnostic session by selecting '
            "the symptoms observed on the vehicle.</p>",
            unsafe_allow_html=True,
        )
        st.button("Start diagnosis", type="primary", on_click=go_to_diagnosis)
        st.write("")
        render(
            """
            <div class="card"><p>
                Analysis results represent candidate components based on
                symptom matching, not a definitive diagnosis.
            </p></div>
            """
        )

    section("Diagnostic workflow")
    steps = [
        ("1", "Input facts", "Select vehicle symptoms."),
        ("2", "Processing", "Process initial facts."),
        ("3", "Rule matching", "Evaluate matching records."),
        ("4", "Result", "Display candidate components."),
    ]
    cards = "".join(
        f'<div class="card"><div class="step-no">{n}</div>'
        f'<div class="step-title">{e(t)}</div>'
        f'<div class="step-desc">{e(d)}</div></div>'
        for n, t, d in steps
    )
    render(f'<div class="grid-4">{cards}</div>')

    render_footer()


# =====================================================
# DIAGNOSIS
# =====================================================

def render_diagnosis(kb):
    page_header(
        "Vehicle diagnosis",
        "Identify potential components through observed symptoms.",
    )

    form, panel = st.columns([1.6, 1], gap="large")

    with form:
        step_heading(1, "Vehicle system")
        selected_category = st.selectbox(
            "Select vehicle system category",
            ["Semua kategori"] + kb["categories"],
            key="diagnosis_category",
        )

        if selected_category == "Semua kategori":
            available_symptoms = kb["symptoms"]
        else:
            available_symptoms = sorted({
                symptom
                for record in kb["records"]
                if record["category"] == selected_category
                for symptom in record["symptoms"]
            })

        step_heading(2, "Observed symptoms")
        selected_symptoms = st.multiselect(
            "Select one or more symptoms",
            options=available_symptoms,
            placeholder="Search and select vehicle symptoms...",
            key="diagnosis_symptoms",
        )
        st.caption(f"{len(selected_symptoms)} symptom(s) selected.")

        analyze = st.button("Run diagnostic analysis", type="primary")

    with panel:
        step_heading(3, "Initial facts")
        if selected_symptoms:
            body = chips(selected_symptoms)
        else:
            body = '<p class="muted">No symptom selected yet.</p>'
        render(
            f"""
            <div class="card">
                <div class="card-title">{len(selected_symptoms)} fact(s) ready</div>
                {body}
                <p style="margin-top:.9rem">
                    Selected symptoms become the starting facts for
                    forward chaining.
                </p>
            </div>
            """
        )

    if analyze:
        if not selected_symptoms:
            st.warning("Please select at least one symptom.")
        else:
            result, entry = run_diagnosis(selected_symptoms)
            store_diagnosis(selected_symptoms, result, entry)

    result = st.session_state.last_result

    if result:
        st.divider()
        section("Diagnostic results")
        st.caption(f"{len(st.session_state.last_symptoms)} symptoms processed.")

        if result["candidates"]:
            candidates = result["candidates"]
            top = max(candidates, key=lambda c: to_pct(c["match_ratio"]))
            st.success(result["message"])

            render(
                f"""
                <div class="card">
                    <div class="cand-head">
                        {gauge(top["match_ratio"], 110)}
                        <div class="cand-main">
                            <div class="muted">Best match</div>
                            <div class="cand-name">{e(top["component"])}</div>
                            <div class="muted">{len(candidates)} candidate component(s) found</div>
                        </div>
                    </div>
                </div>
                """
            )
            st.write("")

            for index, candidate in enumerate(candidates, start=1):
                render_candidate(candidate, index)

            st.warning(
                "Match percentage represents symptom overlap "
                "against a dataset record. It is not the probability "
                "of a component failure."
            )
        else:
            st.warning(result["message"])

        section("Inference trace")
        if result["trace"]:
            lines = "".join(
                f'<div><span class="arrow">→</span>{e(item)}</div>'
                for item in result["trace"]
            )
            render(f'<div class="term">{lines}</div>')
        else:
            st.caption("No matching rule was activated.")

    render_footer()


# =====================================================
# REPORT
# =====================================================

def render_report(kb):
    page_header("Diagnosis reports", "Review and export diagnostic sessions.")

    history = st.session_state.diagnosis_history

    if not history:
        st.info(
            "No diagnosis history available. "
            "Run a diagnostic session first."
        )
    else:
        st.metric("Total diagnosis sessions", len(history))
        st.write("")

        for index, item in enumerate(history, start=1):
            with st.expander(
                f"Session {index} on {item['time']}",
                expanded=(index == 1),
            ):
                render('<div class="field-label">Selected symptoms</div>')
                render(chips(item["symptoms"]))

                render('<div class="field-label">Analysis result</div>')
                st.write(item["message"])
                st.caption(f"Candidate count: {item['candidate_count']}")

                if item["candidates"]:
                    render(
                        f'<div class="card">{candidate_rows(item["candidates"])}</div>'
                    )

        st.divider()
        st.download_button(
            "Download diagnosis report (JSON)",
            data=json.dumps(
                build_report(history), indent=4, ensure_ascii=False
            ),
            file_name="motriva_diagnosis_report.json",
            mime="application/json",
        )
        st.caption(
            "Diagnosis history is stored temporarily "
            "during the current application session."
        )

    render_footer()


# =====================================================
# KNOWLEDGE BASE
# =====================================================

def render_knowledge_base(kb):
    page_header(
        "Knowledge base",
        "Explore the dataset used by the diagnostic engine.",
    )

    render(
        f"""
        <div class="card">
            <div class="card-title">Dataset source</div>
            <p>{e(DATASET["Name"])} by {e(DATASET["Author"])}, {e(DATASET["Repository"])},
            DOI {e(DATASET["DOI"])}. {e(DATASET["License"])}.</p>
        </div>
        """
    )
    st.write("")

    tab1, tab2, tab3 = st.tabs(["Categories", "Symptoms", "Dataset records"])

    with tab1:
        section("Knowledge categories")
        cards = "".join(
            f'<div class="card"><div class="step-no">{kb["category_counts"].get(cat, 0)}</div>'
            f'<div class="step-title">{e(cat)}</div>'
            f'<div class="step-desc">records in this category</div></div>'
            for cat in kb["categories"]
        )
        render(f'<div class="grid-3">{cards}</div>')

    with tab2:
        section("Available symptoms")
        search = st.text_input(
            "Search symptoms", placeholder="Enter symptom keyword..."
        )
        filtered = [
            symptom for symptom in kb["symptoms"]
            if search.casefold() in symptom.casefold()
        ]
        st.caption(f"{len(filtered)} of {len(kb['symptoms'])} symptoms.")
        show_table({"Symptom": filtered})

    with tab3:
        section("Dataset records")
        rows = [
            {
                "Category": record["category"],
                "Component": record["component"],
                "Symptom Count": len(record["symptoms"]),
                "Symptoms": ", ".join(record["symptoms"]),
            }
            for record in kb["records"]
        ]
        show_table(rows)

    render_footer()


# =====================================================
# METHOD & REASONING
# =====================================================

def render_method(kb):
    page_header(
        "Method & reasoning",
        "The inference approach used in the MOTRIVA system.",
    )

    section("Forward chaining")
    st.write("""
    Forward Chaining merupakan teknik inferensi yang memulai
    proses penalaran dari fakta yang tersedia. Sistem kemudian
    mencari aturan yang sesuai dengan fakta tersebut untuk
    menghasilkan kesimpulan atau fakta baru.
    """)

    section("Reasoning workflow")
    nodes = [
        "Input symptoms", "Initial facts", "Fact matching",
        "Matching records", "Candidate components", "Analysis results",
    ]
    parts = []
    for i, node in enumerate(nodes):
        cls = "node end" if i == len(nodes) - 1 else "node"
        parts.append(f'<span class="{cls}">{e(node)}</span>')
        if i < len(nodes) - 1:
            parts.append('<span class="flow-arrow">→</span>')
    render(f'<div class="flow">{"".join(parts)}</div>')

    section("Inference stages")

    with st.expander("1. Initial facts"):
        st.write(
            "Pengguna memilih satu atau beberapa gejala "
            "yang tersedia dalam basis pengetahuan."
        )
    with st.expander("2. Fact matching"):
        st.write(
            "Sistem membandingkan gejala pilihan dengan "
            "informasi gejala dalam record dataset."
        )
    with st.expander("3. Candidate generation"):
        st.write(
            "Komponen yang memiliki kecocokan gejala "
            "dimasukkan sebagai kandidat hasil analisis."
        )
    with st.expander("4. Result ranking"):
        st.write(
            "Kandidat diurutkan berdasarkan nilai kecocokan "
            "dan jumlah gejala yang sesuai."
        )

    st.warning(
        "Implementasi saat ini melakukan pencocokan gejala "
        "terhadap record dataset. Persentase kecocokan bukan "
        "nilai probabilitas kerusakan."
    )

    render_footer()


# =====================================================
# ABOUT
# =====================================================

def render_about(kb):
    page_header(
        "About MOTRIVA",
        "Application profile, technology, and knowledge source.",
    )
    use_hero_image("hero")

    render(
        """
        <div class="hero-card compact">
            <div class="hero-title">Understand<br>your vehicle.</div>
            <div class="hero-sub">
                An intelligent vehicle diagnostic system based on
                a structured automotive knowledge base.
            </div>
        </div>
        """
    )
    st.write("")

    st.write("""
    MOTRIVA merupakan aplikasi sistem pakar berbasis web
    yang dikembangkan untuk membantu mengidentifikasi
    kandidat komponen kendaraan berdasarkan gejala.

    Aplikasi ini dikembangkan sebagai proyek UAS Sistem Cerdas
    dengan menerapkan pendekatan rule-based dan teknik
    inferensi Forward Chaining.
    """)

    section("Technology stack")
    technologies = [
        ("Python", "Programming language"),
        ("Streamlit", "Web application framework"),
        ("JSON", "Knowledge base storage"),
        ("Forward Chaining", "Inference technique"),
    ]
    cards = "".join(
        f'<div class="card"><div class="step-title" style="margin-top:0">{e(t)}</div>'
        f'<div class="step-desc">{e(d)}</div></div>'
        for t, d in technologies
    )
    render(f'<div class="grid-4">{cards}</div>')

    section("Dataset information")
    render(
        f"""
        <div class="card">
            <div class="kv"><span>Name</span><span>{e(DATASET["Name"])}</span></div>
            <div class="kv"><span>Author</span><span>{e(DATASET["Author"])}</span></div>
            <div class="kv"><span>Repository</span><span>{e(DATASET["Repository"])}</span></div>
            <div class="kv"><span>DOI</span><span>{e(DATASET["DOI"])}</span></div>
            <div class="kv"><span>License</span><span>{e(DATASET["License"])}</span></div>
        </div>
        """
    )
    st.markdown(f"[Open dataset repository]({DATASET['URL']})")

    section("System limitations")
    limitations = [
        "Hasil analisis merupakan kandidat komponen, bukan diagnosis pasti.",
        "Dataset bersifat umum dan tidak khusus kendaraan Indonesia.",
        "Hasil bergantung pada informasi dalam basis pengetahuan.",
        "Pemeriksaan langsung oleh teknisi tetap diperlukan.",
        "Riwayat diagnosis hanya tersimpan selama sesi aplikasi.",
    ]
    rows = "".join(f'<div class="row"><span class="name">{e(x)}</span></div>' for x in limitations)
    render(f'<div class="card">{rows}</div>')
    st.write("")

    st.info(
        "MOTRIVA merupakan proyek akademik dan bukan pengganti "
        "pemeriksaan profesional kendaraan."
    )

    render_footer()


# =====================================================
# ROUTING TABLE (urutan = urutan menu sidebar)
# =====================================================

PAGES = {
    "Dashboard": render_dashboard,
    "Diagnosis": render_diagnosis,
    "Laporan": render_report,
    "Basis Pengetahuan": render_knowledge_base,
    "Metode & Penalaran": render_method,
    "Tentang MOTRIVA": render_about,
}