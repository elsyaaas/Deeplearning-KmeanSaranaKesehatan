from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Klaster Provinsi Berdasarkan Sarana Kesehatan Desa",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Rapikan jarak bawaan Streamlit dan sembunyikan menu/footer agar tampil sama seperti HTML
st.markdown(
    """
    <style>
    .block-container {padding: 0 !important; max-width: 100% !important;}
    header[data-testid="stHeader"], footer, #MainMenu {display: none !important;}
    iframe {border: 0;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
components.html(html, height=1400, scrolling=True)
