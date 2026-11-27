"""Design system MOTRIVA.

Arah visual: instrument cluster kendaraan.
- Palet : grafit gelap + amber lampu indikator (satu aksen saja).
- Tipe  : Big Shoulders Display (angka & judul, mirip numerik panel
          instrumen) + Hanken Grotesk (teks).
- Bentuk: radius bertingkat (hero > kartu > chip), tanpa bayangan,
          tanpa gradasi dekoratif.

Ganti warna aksen cukup dengan mengubah --amber dan --amber-hi.
"""
import streamlit as st

FONTS = (
    "@import url('https://fonts.googleapis.com/css2?"
    "family=Big+Shoulders+Display:wght@600;800;900"
    "&family=Hanken+Grotesk:wght@400;500;600;700&display=swap');"
)

CSS = """
:root{
  --bg:#121316; --panel:#1a1c20; --raised:#21242a;
  --line:#2c3036; --line-2:#3a3f47;
  --amber:#e8a33d; --amber-hi:#f6c46b; --amber-bg:rgba(232,163,61,.13);
  --text:#eceae4; --muted:#8f939b;
  --font-display:'Big Shoulders Display','Arial Narrow',sans-serif;
  --font-body:'Hanken Grotesk','Segoe UI',sans-serif;
  --font-mono:ui-monospace,'SF Mono',Menlo,Consolas,monospace;
}

/* ---------- base ---------- */
.stApp{background:var(--bg);color:var(--text);font-family:var(--font-body)}
[data-testid="stHeader"]{background:transparent}
#MainMenu,footer{visibility:hidden}
.block-container{max-width:1380px;padding-top:2.2rem;padding-bottom:3rem}
h1,h2,h3{font-family:var(--font-display)}
h1{font-weight:800!important;text-transform:uppercase;letter-spacing:.01em!important;
   font-size:3.2rem!important;line-height:1!important;padding:0 0 .35rem!important}
hr{border-color:var(--line)}
.page-description{color:var(--muted);font-size:.96rem;margin:0 0 1.2rem;max-width:62ch}

/* ---------- sidebar ---------- */
[data-testid="stSidebar"]{background:#0e0f11;border-right:1px solid var(--line)}
[data-testid="stSidebar"]>div:first-child{padding-top:1.6rem}
[data-testid="stSidebar"] [role="radiogroup"]{gap:.2rem}
[data-testid="stSidebar"] [role="radiogroup"] label{
  width:100%;padding:.55rem .8rem;border-radius:8px;cursor:pointer}
[data-testid="stSidebar"] [role="radiogroup"] label>div:first-child{display:none}
[data-testid="stSidebar"] [role="radiogroup"] label:hover{background:var(--panel)}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked){
  background:var(--raised);box-shadow:inset 3px 0 0 var(--amber)}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) p{
  color:var(--amber-hi);font-weight:600}

.brand{font-family:var(--font-display);font-weight:900;font-size:2.1rem;
  letter-spacing:.14em;line-height:1;color:var(--text)}
.brand::before{content:"";display:inline-block;width:.5rem;height:.5rem;
  background:var(--amber);margin-right:.65rem;transform:rotate(45deg);vertical-align:.25em}
.brand-sub{color:var(--muted);font-size:.8rem;margin-top:.45rem}

.kv{display:flex;justify-content:space-between;gap:1rem;font-size:.85rem;
  padding:.5rem 0;border-bottom:1px solid var(--line)}
.kv span:first-child{color:var(--muted)}
.kv span:last-child{color:var(--text);font-weight:600;text-align:right}

/* ---------- headings ---------- */
.section-heading{font-family:var(--font-display);font-weight:800;font-size:1.7rem;
  letter-spacing:.02em;line-height:1.1;margin:2rem 0 .35rem}
.section-note{color:var(--muted);font-size:.86rem;margin:0 0 .9rem;max-width:70ch}
.step-head{display:flex;align-items:center;gap:.7rem;margin:1.6rem 0 .6rem;
  font-family:var(--font-display);font-weight:800;font-size:1.5rem}
.step-badge{display:inline-grid;place-items:center;width:1.7rem;height:1.7rem;
  border-radius:50%;background:var(--amber);color:#1a1205;font-size:.95rem;font-weight:900}

/* ---------- surfaces ---------- */
.card{background:var(--panel);border:1px solid var(--line);border-radius:14px;
  padding:1.2rem 1.3rem}
.card-title{font-family:var(--font-display);font-weight:800;font-size:1.25rem;margin-bottom:.5rem}
.card p,.card .muted{color:var(--muted);font-size:.88rem;line-height:1.65;margin:0}
.muted{color:var(--muted)}
.field-label{color:var(--muted);font-size:.8rem;font-weight:600;margin:1.1rem 0 .45rem}

.kpi{background:var(--panel);border:1px solid var(--line);border-radius:14px;
  padding:1rem 1.2rem 1.1rem}
.kpi-label{color:var(--muted);font-size:.82rem}
.kpi-value{font-family:var(--font-display);font-weight:800;font-size:3rem;
  line-height:1;margin-top:.5rem;color:var(--text)}

/* ---------- hero ---------- */
.hero-card{position:relative;overflow:hidden;min-height:350px;border-radius:22px;
  border:1px solid var(--line);padding:2.2rem 2.4rem;display:flex;
  flex-direction:column;justify-content:flex-end;background-color:var(--raised);
  background-image:repeating-linear-gradient(90deg,rgba(255,255,255,.035) 0 1px,transparent 1px 72px)}
.hero-card.compact{min-height:250px}
.hero-title{font-family:var(--font-display);font-weight:900;text-transform:uppercase;
  font-size:clamp(2.8rem,6vw,5.2rem);line-height:.92;letter-spacing:.005em}
.hero-sub{max-width:52ch;color:#b9b6ae;font-size:.96rem;line-height:1.7;margin-top:1rem}
.hero-meta{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1.3rem}
.hero-meta span{border:1px solid var(--line-2);border-radius:6px;padding:.25rem .65rem;
  font-size:.78rem;color:#c9c6be;background:rgba(18,19,22,.55)}

.side-card{min-height:350px;display:flex;flex-direction:column;
  justify-content:space-between;align-items:flex-start}
.side-name{font-family:var(--font-display);font-weight:800;font-size:1.6rem;line-height:1.1}

/* ---------- gauge ---------- */
.gauge{display:block}
.g-track{fill:none;stroke:var(--line-2);stroke-width:7;stroke-linecap:round}
.g-arc{fill:none;stroke:var(--amber);stroke-width:7;stroke-linecap:round}
.g-num{font-family:var(--font-display);font-weight:800;font-size:27px;fill:var(--text);
  text-anchor:middle}
.g-unit{font-family:var(--font-body);font-size:7px;fill:var(--muted);text-anchor:middle}

/* ---------- chips, bars, rows ---------- */
.chips{display:flex;flex-wrap:wrap;gap:.4rem}
.chip{font-size:.8rem;padding:.25rem .6rem;border-radius:6px;border:1px solid var(--line-2);
  color:#bdbab2;background:var(--raised)}
.chip.on{border-color:rgba(232,163,61,.5);background:var(--amber-bg);color:var(--amber-hi)}

.bar-row{margin:.9rem 0}
.bar-label{display:flex;justify-content:space-between;gap:12px;font-size:.84rem;
  color:#c9c6be;margin-bottom:.4rem}
.bar-label b{font-family:var(--font-display);font-weight:800;font-size:1.05rem;color:var(--amber-hi)}
.bar-track{height:6px;background:var(--raised);border-radius:99px;overflow:hidden}
.bar-fill{height:100%;background:var(--amber);border-radius:99px}

.row{display:flex;align-items:center;gap:1rem;padding:.6rem 0;border-bottom:1px solid var(--line);
  font-size:.88rem}
.row:last-child{border-bottom:none}
.row .name{flex:1}
.row .mini{width:110px;height:4px;background:var(--raised);border-radius:9px;overflow:hidden}
.row .mini i{display:block;height:100%;background:var(--amber)}
.row .pct{font-family:var(--font-display);font-weight:800;font-size:1.1rem;
  color:var(--amber-hi);min-width:3.2rem;text-align:right}

/* ---------- grids ---------- */
.grid-2,.grid-3,.grid-4{display:grid;gap:.9rem}
.grid-2{grid-template-columns:repeat(2,1fr)}
.grid-3{grid-template-columns:repeat(3,1fr)}
.grid-4{grid-template-columns:repeat(4,1fr)}
@media (max-width:900px){.grid-3,.grid-4{grid-template-columns:repeat(2,1fr)}}
@media (max-width:560px){.grid-2,.grid-3,.grid-4{grid-template-columns:1fr}}
.step-no{font-family:var(--font-display);font-weight:900;font-size:2.2rem;line-height:1;
  color:var(--amber)}
.step-title{font-weight:700;margin-top:.5rem}
.step-desc{color:var(--muted);font-size:.85rem;margin-top:.3rem;line-height:1.55}

/* ---------- candidate card ---------- */
.cand-head{display:flex;align-items:center;gap:1.2rem;margin-bottom:.2rem}
.cand-thumb{width:96px;height:72px;border-radius:10px;object-fit:cover;
  border:1px solid var(--line)}
.cand-main{flex:1}
.cand-name{font-family:var(--font-display);font-weight:800;font-size:1.9rem;line-height:1.05}
.timeline{border-left:1px solid var(--line-2);margin:.3rem 0 0 .45rem;padding-left:1.2rem}
.tl-item{position:relative;padding-bottom:1.1rem}
.tl-item::before{content:"";position:absolute;left:-1.5rem;top:.4rem;width:.55rem;
  height:.55rem;border-radius:50%;background:var(--amber)}
.tl-title{font-weight:600;font-size:.92rem;margin-bottom:.4rem}

.term{font-family:var(--font-mono);font-size:.8rem;background:#0b0c0e;
  border:1px solid var(--line);border-radius:10px;padding:1rem 1.1rem;
  color:#bdbab2;line-height:1.9}
.term .arrow{color:var(--amber);margin-right:.6rem}

.flow{display:flex;flex-wrap:wrap;align-items:center;gap:.5rem}
.node{padding:.55rem .85rem;border:1px solid var(--line-2);border-radius:8px;
  background:var(--raised);font-size:.85rem;font-weight:500}
.node.end{border-color:var(--amber);color:var(--amber-hi)}
.flow-arrow{color:var(--amber)}

.footer{border-top:1px solid var(--line);margin-top:3rem;padding-top:1.1rem;
  color:#7b7f87;font-size:.78rem;line-height:1.8}

/* ---------- streamlit widgets ---------- */
.stButton>button,.stDownloadButton>button{width:100%;min-height:46px;border-radius:10px;
  font-weight:600;background:var(--raised);border:1px solid var(--line-2);color:var(--text)}
.stButton>button:hover,.stDownloadButton>button:hover{border-color:var(--amber);color:var(--amber-hi)}
.stButton>button[kind="primary"],button[data-testid="stBaseButton-primary"]{
  background:var(--amber);border:1px solid var(--amber);color:#1a1205}
.stButton>button[kind="primary"]:hover,button[data-testid="stBaseButton-primary"]:hover{
  background:var(--amber-hi);border-color:var(--amber-hi);color:#1a1205}
[data-baseweb="select"]>div,.stTextInput input{background:var(--panel);
  border-color:var(--line-2);border-radius:10px}
[data-baseweb="tag"]{background:var(--amber-bg)!important;color:var(--amber-hi)!important;
  border-radius:6px!important}
[data-testid="stExpander"]{background:var(--panel);border:1px solid var(--line);border-radius:14px}
[data-testid="stExpander"] summary{font-weight:600}
[data-testid="stMetric"]{background:var(--panel);border:1px solid var(--line);
  border-radius:14px;padding:.9rem 1.1rem}
.stTabs [data-baseweb="tab-list"]{gap:1.6rem;border-bottom:1px solid var(--line)}
.stTabs [data-baseweb="tab"]{background:transparent}
.stTabs [aria-selected="true"]{color:var(--amber-hi)}
[data-baseweb="tab-highlight"]{background:var(--amber)!important}
[data-testid="stAlert"]{border-radius:10px}
[data-testid="stDataFrame"]{border:1px solid var(--line);border-radius:10px}
.stCaption{color:var(--muted)}
"""


def apply_theme():
    st.markdown(f"<style>{FONTS}{CSS}</style>", unsafe_allow_html=True)