"""Komponen UI reusable. Tidak ada logika inferensi di sini."""
import base64
import html
import math
import mimetypes
import re
from pathlib import Path

import streamlit as st

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png", ".webp")

# Atribusi dataset (wajib dipertahankan sesuai lisensi CC BY 4.0)
DATASET = {
    "Name": "Automotive Faults Dataset",
    "Author": "Peter Obike",
    "Repository": "Zenodo",
    "DOI": "10.5281/zenodo.15626055",
    "License": "Creative Commons Attribution 4.0 (CC BY 4.0)",
    "URL": "https://zenodo.org/records/15626055",
}


# =====================================================
# HELPERS
# =====================================================

def e(value):
    """Escape teks sebelum disisipkan ke HTML."""
    return html.escape(str(value))


def render(markup):
    """Render HTML. Spasi awal dan baris kosong dibuang supaya
    Markdown Streamlit tidak menganggapnya blok kode."""
    lines = (line.strip() for line in markup.strip().splitlines())
    st.markdown("\n".join(line for line in lines if line), unsafe_allow_html=True)


def to_pct(value):
    try:
        return max(0.0, min(100.0, float(value)))
    except (TypeError, ValueError):
        return 0.0


def show_table(data):
    """st.dataframe selebar kontainer, kompatibel lintas versi Streamlit."""
    try:
        st.dataframe(data, hide_index=True, width="stretch")
    except Exception:
        st.dataframe(data, hide_index=True, use_container_width=True)


# =====================================================
# IMAGES
# =====================================================

@st.cache_data(show_spinner=False)
def _encode_image(path, mtime):
    mime = mimetypes.guess_type(path)[0] or "image/jpeg"
    data = base64.b64encode(Path(path).read_bytes()).decode()
    return f"data:{mime};base64,{data}"


def find_image(name):
    """Cari assets/<name>.(jpg|jpeg|png|webp). Kembalikan data URI atau None."""
    for ext in IMAGE_EXTENSIONS:
        path = ASSETS_DIR / f"{name}{ext}"
        if path.is_file():
            return _encode_image(str(path), path.stat().st_mtime)
    return None


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-")


def use_hero_image(name="hero"):
    """Pasang assets/hero.* sebagai latar .hero-card jika file tersedia."""
    uri = find_image(name)
    if uri:
        st.markdown(
            "<style>.hero-card{background-image:"
            "linear-gradient(90deg,rgba(18,19,22,.96) 0%,"
            "rgba(18,19,22,.72) 45%,rgba(18,19,22,.12) 100%),"
            f"url('{uri}');background-size:cover;"
            "background-position:center right}</style>",
            unsafe_allow_html=True,
        )
    return bool(uri)


# =====================================================
# SMALL BUILDING BLOCKS (return HTML strings)
# =====================================================

def gauge(value, size=120, unit="% match"):
    """Gauge 270 derajat ala panel instrumen. value=None menampilkan strip."""
    pct = None if value is None else to_pct(value)
    radius = 44
    full = 2 * math.pi * radius
    sweep = full * 0.75
    filled = sweep * (pct or 0) / 100
    arc = (
        f'<circle class="g-arc" cx="50" cy="50" r="{radius}" '
        f'stroke-dasharray="{filled:.2f} {full:.2f}" '
        f'transform="rotate(135 50 50)"/>'
        if filled > 0 else ""
    )
    number = "—" if pct is None else f"{pct:.0f}"
    label = "" if pct is None else f'<text class="g-unit" x="50" y="70">{e(unit)}</text>'
    return (
        f'<svg class="gauge" viewBox="0 0 100 100" '
        f'style="width:{size}px;height:{size}px">'
        f'<circle class="g-track" cx="50" cy="50" r="{radius}" '
        f'stroke-dasharray="{sweep:.2f} {full:.2f}" '
        f'transform="rotate(135 50 50)"/>'
        f'{arc}<text class="g-num" x="50" y="58">{number}</text>{label}</svg>'
    )


def chips(items, highlight=None):
    """Daftar chip. highlight: himpunan item yang diberi warna aksen
    (None = semua diberi aksen)."""
    parts = []
    for item in items:
        on = highlight is None or item in highlight
        parts.append(f'<span class="chip{" on" if on else ""}">{e(item)}</span>')
    return f'<div class="chips">{"".join(parts)}</div>'


def candidate_rows(candidates):
    rows = []
    for candidate in candidates:
        pct = to_pct(candidate["match_ratio"])
        rows.append(
            f'<div class="row"><span class="name">{e(candidate["component"])}</span>'
            f'<span class="mini"><i style="width:{pct:.0f}%"></i></span>'
            f'<span class="pct">{e(candidate["match_ratio"])}%</span></div>'
        )
    return "".join(rows)


# =====================================================
# PAGE-LEVEL COMPONENTS
# =====================================================

def page_header(title, description):
    st.title(title)
    st.markdown(
        f'<div class="page-description">{e(description)}</div>',
        unsafe_allow_html=True,
    )


def section(title, note=None):
    st.markdown(f'<div class="section-heading">{e(title)}</div>', unsafe_allow_html=True)
    if note:
        st.markdown(f'<div class="section-note">{e(note)}</div>', unsafe_allow_html=True)


def step_heading(number, title):
    render(
        f'<div class="step-head"><span class="step-badge">{number}</span>{e(title)}</div>'
    )


def metric_item(label, value):
    render(
        f'<div class="kpi"><div class="kpi-label">{e(label)}</div>'
        f'<div class="kpi-value">{e(value)}</div></div>'
    )


def category_bars(category_counts):
    if not category_counts:
        st.caption("Belum ada data kategori.")
        return
    max_count = max(category_counts.values(), default=1) or 1
    rows = []
    for category, count in sorted(
        category_counts.items(), key=lambda item: item[1], reverse=True
    ):
        width = count / max_count * 100
        rows.append(
            f'<div class="bar-row"><div class="bar-label"><span>{e(category)}</span>'
            f"<b>{count}</b></div>"
            f'<div class="bar-track"><div class="bar-fill" style="width:{width:.1f}%">'
            f"</div></div></div>"
        )
    render("".join(rows))


def render_footer():
    render(
        f"""
        <div class="footer">
            MOTRIVA, intelligent vehicle diagnostic system. Academic project for Sistem Cerdas.<br>
            Dataset: {e(DATASET["Name"])} by {e(DATASET["Author"])}
            ({e(DATASET["Repository"])}, DOI {e(DATASET["DOI"])}),
            licensed under {e(DATASET["License"])}.
        </div>
        """
    )


def render_candidate(candidate, index):
    """Kartu hasil diagnosis. Data yang ditampilkan sama seperti sebelumnya."""
    title = (
        f"{index}. {candidate['component']} "
        f"({candidate['match_ratio']}% match)"
    )
    matched = set(candidate["matched_symptoms"])

    with st.expander(title, expanded=(index == 1)):
        thumb_uri = find_image(f"categories/{slugify(candidate['category'])}")
        thumb = (
            f'<img class="cand-thumb" src="{thumb_uri}" alt="">' if thumb_uri else ""
        )
        render(
            f"""
            <div class="cand-head">
                {thumb}
                <div class="cand-main">
                    <div class="muted">Kategori: {e(candidate["category"])}</div>
                    <div class="cand-name">{e(candidate["component"])}</div>
                    <div class="muted">{len(matched)} of {len(candidate["symptoms"])}
                    dataset symptoms matched</div>
                </div>
                {gauge(candidate["match_ratio"], 104)}
            </div>
            """
        )

        render('<div class="field-label">Gejala yang cocok</div>')
        render(chips(candidate["matched_symptoms"]))

        render('<div class="field-label">Gejala dalam dataset</div>')
        render(chips(candidate["symptoms"], highlight=matched))

        render('<div class="field-label">Langkah pemeriksaan dari dataset</div>')
        items = []
        for examination in candidate["examinations"]:
            items.append(
                '<div class="tl-item">'
                f'<div class="tl-title">{examination["step_index"] + 1}. '
                f'{e(examination["step"])}</div>'
                f'{chips(examination["options"], highlight=set())}'
                "</div>"
            )
        render(f'<div class="timeline">{"".join(items)}</div>')
        st.caption("Chip pada tiap langkah adalah pilihan hasil pemeriksaan.")


# =====================================================
# SIDEBAR
# =====================================================

def render_sidebar(kb, nav_items):
    with st.sidebar:
        render(
            '<div class="brand">MOTRIVA</div>'
            '<div class="brand-sub">Intelligent diagnostics</div>'
        )
        st.write("")
        st.divider()

        st.caption("Menu")
        page = st.radio(
            "Main Navigation",
            nav_items,
            key="page_navigation",
            label_visibility="collapsed",
        )

        st.divider()
        st.caption("System information")
        render(
            f"""
            <div class="kv"><span>Inference method</span><span>Forward chaining</span></div>
            <div class="kv"><span>Knowledge categories</span><span>{len(kb["categories"])}</span></div>
            <div class="kv"><span>Available symptoms</span><span>{len(kb["symptoms"])}</span></div>
            <div class="kv"><span>Knowledge records</span><span>{len(kb["records"])}</span></div>
            """
        )

        st.divider()
        st.caption("MOTRIVA / version 3.0")
        st.caption("UAS Sistem Cerdas")
    return page