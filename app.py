import streamlit as st

# Harus menjadi perintah Streamlit pertama
st.set_page_config(
    page_title="MOTRIVA | Vehicle Diagnostic System",
    page_icon="🛠️",
    layout="wide",
    initial_sidebar_state="expanded",
)

from services import load_knowledge
from ui.components import render_sidebar
from ui.pages import PAGES
from ui.state import init_state
from ui.theme import apply_theme

init_state()
apply_theme()

kb = load_knowledge()
page = render_sidebar(kb, list(PAGES))
PAGES[page](kb)