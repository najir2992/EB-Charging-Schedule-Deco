"""
styling.py - industrial look & feel (colours, fonts, header banner, logo, icons).

Design: steel-grey workspace, navy control panels, safety-orange accents,
Material Symbols icons, condensed industrial typography.
Visual only - no effect on calculations.
"""

from datetime import datetime
from pathlib import Path

import streamlit as st

ASSETS = Path(__file__).resolve().parent / "assets"

# ---------------- palette ----------------
NAVY = "#13293d"        # control panels, header, sidebar
NAVY_2 = "#1f4060"      # gradient end
STEEL_BG = "#eef1f5"    # workspace background
PANEL = "#ffffff"       # cards
LINE = "#c9d3dd"        # borders
TEXT = "#1b2a38"
MUTED = "#5b6b7b"
ORANGE = "#e8710a"      # safety orange (primary actions, charging)
AMBER = "#f5b700"       # hazard stripe
GREEN = "#2e9e5b"       # status OK


def _css() -> str:
    return f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600&family=Barlow+Condensed:wght@500;600;700&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@24,500,0,0');

html, body, .stApp, .stMarkdown, p, label, input, textarea, li, td, th {{
    font-family: 'Barlow', 'Segoe UI', sans-serif;
}}
/* keep Streamlit's icon font on icons (otherwise the icon NAME is shown as text) */
[data-testid="stIconMaterial"], span[data-testid*="Icon"], .material-symbols-rounded,
.stButton button span[data-testid="stIconMaterial"],
.stFormSubmitButton button span[data-testid="stIconMaterial"],
.stDownloadButton button span[data-testid="stIconMaterial"] {{
    font-family: 'Material Symbols Rounded' !important;
    text-transform: none !important; letter-spacing: normal !important;
}}
h1, h2, h3, h4, .ind-title {{
    font-family: 'Barlow Condensed', 'Segoe UI', sans-serif !important;
    letter-spacing: .3px;
}}

/* ---------- workspace ---------- */
.stApp {{
    background:
      linear-gradient(rgba(19,41,61,.035) 1px, transparent 1px) 0 0 / 28px 28px,
      linear-gradient(90deg, rgba(19,41,61,.035) 1px, transparent 1px) 0 0 / 28px 28px,
      {STEEL_BG};
}}
.block-container {{ padding-top: 4.2rem; padding-bottom: 4rem; max-width: 1500px; }}

/* ---------- top bar (navigation) ---------- */
[data-testid="stHeader"] {{
    background: linear-gradient(90deg, {NAVY} 0%, {NAVY_2} 100%);
    border-bottom: 4px solid transparent;
    border-image: repeating-linear-gradient(45deg, {AMBER} 0 12px, #1b1b1b 12px 24px) 4;
}}
[data-testid="stHeader"] a, [data-testid="stHeader"] span,
[data-testid="stHeader"] p, [data-testid="stHeader"] button {{ color: #e6edf3 !important; }}
[data-testid="stHeader"] a:hover {{ background: rgba(255,255,255,.08) !important; }}

/* ---------- sidebar ---------- */
[data-testid="stSidebar"] {{ background: {NAVY}; border-right: 3px solid {ORANGE}; }}
[data-testid="stSidebar"] * {{ color: #e6edf3; }}
[data-testid="stSidebar"] button {{ background: rgba(255,255,255,.06);
    border: 1px solid rgba(255,255,255,.25); }}
[data-testid="stSidebar"] button:hover {{ border-color: {ORANGE}; color: {ORANGE}; }}

/* ---------- page header banner ---------- */
.ind-banner {{
    display: flex; align-items: center; gap: 18px;
    background: linear-gradient(100deg, {NAVY} 0%, {NAVY_2} 70%, #2c5a80 100%);
    color: #fff; border-radius: 10px; padding: 18px 24px; margin: 0 0 18px 0;
    border-left: 8px solid {ORANGE};
    box-shadow: 0 4px 14px rgba(19,41,61,.18);
}}
.ind-banner .ind-icon {{
    font-family: 'Material Symbols Rounded'; font-size: 44px; line-height: 1;
    color: {ORANGE}; background: rgba(255,255,255,.08); border-radius: 10px; padding: 10px;
}}
.ind-banner .ind-title {{ font-size: 2rem; font-weight: 700; margin: 0; line-height: 1.1;
    text-transform: uppercase; color: #fff; }}
.ind-banner .ind-sub {{ color: #b9c8d6; margin-top: 4px; font-size: .98rem; }}
.ind-banner .ind-chips {{ margin-left: auto; display: flex; gap: 8px; flex-wrap: wrap;
    justify-content: flex-end; }}
.ind-chip {{ font-size: .8rem; padding: 4px 10px; border-radius: 999px;
    background: rgba(255,255,255,.1); border: 1px solid rgba(255,255,255,.2);
    color: #e6edf3; white-space: nowrap; }}
.ind-dot {{ display: inline-block; width: 8px; height: 8px; border-radius: 50%;
    background: {GREEN}; margin-right: 6px; box-shadow: 0 0 6px {GREEN}; }}

/* ---------- section titles ---------- */
.ind-section {{ display: flex; align-items: center; gap: 10px; margin: 4px 0 10px 0;
    font-family: 'Barlow Condensed', sans-serif; font-weight: 700; font-size: 1.25rem;
    color: {NAVY}; text-transform: uppercase; letter-spacing: .5px; }}
.ind-section .ms {{ font-family: 'Material Symbols Rounded'; font-size: 24px; color: #fff;
    background: {ORANGE}; border-radius: 6px; padding: 3px; }}

/* ---------- cards (bordered containers) ---------- */
[data-testid="stVerticalBlockBorderWrapper"] {{
    background: {PANEL}; border: 1px solid {LINE} !important; border-radius: 10px;
    border-top: 4px solid {NAVY} !important;
    box-shadow: 0 2px 8px rgba(19,41,61,.06);
}}

/* ---------- KPI tiles ---------- */
[data-testid="stMetric"] {{
    background: {PANEL}; border: 1px solid {LINE}; border-left: 6px solid {ORANGE};
    border-radius: 8px; padding: 12px 14px; box-shadow: 0 2px 6px rgba(19,41,61,.06);
}}
[data-testid="stMetricLabel"] p {{ text-transform: uppercase; font-size: .78rem !important;
    letter-spacing: .6px; color: {MUTED} !important; font-weight: 600; }}
[data-testid="stMetricValue"] {{ font-family: 'Barlow Condensed', sans-serif;
    font-weight: 700; color: {NAVY}; }}

/* ---------- tabs ---------- */
.stTabs [data-baseweb="tab-list"] {{ gap: 4px; border-bottom: 2px solid {LINE}; }}
.stTabs [data-baseweb="tab"] {{
    background: #dde4eb; border-radius: 8px 8px 0 0; padding: 8px 16px; color: {NAVY};
}}
.stTabs [data-baseweb="tab"] p {{
    font-family: 'Barlow Condensed', sans-serif; font-weight: 600; font-size: 1.02rem;
    text-transform: uppercase; letter-spacing: .4px;
}}
.stTabs [aria-selected="true"] {{ background: {NAVY} !important; color: #fff !important; }}
.stTabs [aria-selected="true"] p {{ color: #fff !important; }}
.stTabs [data-baseweb="tab-highlight"] {{ background: {ORANGE}; height: 3px; }}

/* ---------- buttons ---------- */
.stButton button p, .stDownloadButton button p, .stFormSubmitButton button p {{
    font-weight: 600; text-transform: uppercase; letter-spacing: .5px;
    font-family: 'Barlow Condensed', sans-serif; font-size: 1rem;
}}
.stButton button, .stDownloadButton button, .stFormSubmitButton button {{ border-radius: 6px; }}
.stButton button[kind="primary"], .stDownloadButton button[kind="primary"],
.stFormSubmitButton button[kind="primary"],
.stFormSubmitButton button[kind="primaryFormSubmit"] {{
    color: #fff !important;
    background: linear-gradient(180deg, #f2862a 0%, {ORANGE} 100%);
    border: 1px solid #c95f05; box-shadow: 0 3px 0 #b35404;
}}
.stButton button[kind="primary"]:active,
.stFormSubmitButton button[kind="primaryFormSubmit"]:active {{ transform: translateY(2px); box-shadow: 0 1px 0 #b35404; }}

/* ---------- expanders, tables, alerts ---------- */
[data-testid="stExpander"] details {{ background: {PANEL}; border: 1px solid {LINE};
    border-radius: 8px; }}
[data-testid="stExpander"] summary p {{ font-weight: 600; color: {NAVY}; }}
[data-testid="stDataFrame"], [data-testid="stDataEditor"] {{ border: 1px solid {LINE};
    border-radius: 6px; background: {PANEL}; }}
[data-testid="stAlert"] {{ border-radius: 8px; border-left-width: 6px !important; }}

/* ---------- footer status bar ---------- */
.ind-footer {{
    position: fixed; left: 0; right: 0; bottom: 0; z-index: 99;
    background: {NAVY}; color: #b9c8d6; font-size: .78rem;
    padding: 5px 18px; display: flex; gap: 22px; align-items: center;
    border-top: 3px solid {ORANGE};
}}
.ind-footer b {{ color: #fff; font-weight: 600; }}
</style>
"""


def apply_theme():
    """Inject the industrial CSS. Call once per run, after st.set_page_config."""
    st.markdown(_css(), unsafe_allow_html=True)
    logo, icon = ASSETS / "logo_wide.svg", ASSETS / "logo_icon.svg"
    if logo.exists() and hasattr(st, "logo"):
        try:
            st.logo(str(logo), icon_image=str(icon), size="large")
        except TypeError:                       # older Streamlit without `size`
            st.logo(str(logo), icon_image=str(icon))


def login_theme():
    """Dark control-room background for the login screen."""
    st.markdown(f"""
<style>
.stApp {{
  background:
    radial-gradient(circle at 20% 20%, rgba(232,113,10,.18), transparent 40%),
    radial-gradient(circle at 80% 90%, rgba(44,90,128,.55), transparent 50%),
    linear-gradient(rgba(255,255,255,.04) 1px, transparent 1px) 0 0 / 32px 32px,
    linear-gradient(90deg, rgba(255,255,255,.04) 1px, transparent 1px) 0 0 / 32px 32px,
    {NAVY} !important;
}}
[data-testid="stHeader"] {{ background: transparent; border: none; }}
[data-testid="stForm"] {{ background: #ffffff; border-radius: 12px; border: none;
  border-top: 6px solid {ORANGE}; box-shadow: 0 12px 40px rgba(0,0,0,.35); padding: 26px; }}
.login-brand {{ text-align: center; color: #fff; margin-bottom: 18px; }}
.login-brand .ms {{ font-family: 'Material Symbols Rounded'; font-size: 58px; color: {ORANGE};
  background: rgba(255,255,255,.08); border-radius: 16px; padding: 12px; }}
.login-brand h1 {{ color: #fff !important; text-transform: uppercase; font-size: 2rem;
  margin: 12px 0 0 0; }}
.login-brand p {{ color: #b9c8d6; margin: 4px 0 0 0; }}
.login-stripe {{ height: 6px; margin: 16px auto 0; width: 160px; border-radius: 3px;
  background: repeating-linear-gradient(45deg, {AMBER} 0 10px, #1b1b1b 10px 20px); }}
.ind-footer {{ display: none; }}
[data-testid="stAlert"] p {{ color: inherit; }}
</style>""", unsafe_allow_html=True)


def page_header(icon: str, title: str, subtitle: str = "", chips: list[str] | None = None):
    """Navy banner at the top of each page. `icon` = Material Symbols name, e.g. 'ev_station'."""
    chips_html = "".join(f'<span class="ind-chip">{c}</span>' for c in (chips or []))
    st.markdown(f"""
<div class="ind-banner">
  <span class="ind-icon">{icon}</span>
  <div><div class="ind-title">{title}</div><div class="ind-sub">{subtitle}</div></div>
  <div class="ind-chips">{chips_html}</div>
</div>""", unsafe_allow_html=True)


def section(icon: str, text: str):
    """Section title with an orange icon badge."""
    st.markdown(f'<div class="ind-section"><span class="ms">{icon}</span>{text}</div>',
                unsafe_allow_html=True)


def status_chip(text="System online"):
    return f'<span class="ind-dot"></span>{text}'


def footer(user_name: str):
    st.markdown(f"""
<div class="ind-footer">
  <span>{status_chip()}</span>
  <span>Engine: <b>Hybrid MILP–ACO</b> · Decision support: <b>Fuzzy TOPSIS</b></span>
  <span>Operator: <b>{user_name}</b></span>
  <span style="margin-left:auto">{datetime.now():%d %b %Y · %H:%M}</span>
</div>""", unsafe_allow_html=True)
