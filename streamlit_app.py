from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="動物園タイルゲーム",
    page_icon="🦁",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.title("🦁 動物園タイルゲーム")
st.caption("GitHub / Streamlit Community Cloud にそのまま載せやすい構成です。")

html_path = Path(__file__).with_name("zoo_tile_game.html")
html = html_path.read_text(encoding="utf-8")

components.html(html, height=980, scrolling=False)
