import streamlit as st
import pandas as pd
import numpy as np
import joblib
import textwrap


def render_html(html_str):
    st.markdown(textwrap.dedent(html_str).strip(), unsafe_allow_html=True)


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="CreditWise AI • Data-Driven Loan Approval Prediction",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# =========================================================
# LAVENDER-INDIGO FINTECH UI • ROBOTO • AUTO LIGHT/DARK
# =========================================================

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700;900&display=swap');

    /* =====================================================
       DESIGN TOKENS: LIGHT MODE (DEFAULT)
       ===================================================== */
    :root {
        --bg-base: #f4f5ff;
        --bg-mesh:
            radial-gradient(ellipse 75% 45% at 15% 0%, rgba(165, 180, 252, 0.34) 0%, transparent 60%),
            radial-gradient(ellipse 70% 45% at 88% 8%, rgba(196, 181, 253, 0.36) 0%, transparent 58%),
            radial-gradient(ellipse 80% 45% at 50% 100%, rgba(199, 210, 254, 0.40) 0%, transparent 60%);
        --card-bg: rgba(255, 255, 255, 0.94);
        --card-inner: #f8f9ff;
        --card-border: rgba(199, 210, 254, 0.85);
        --card-border-hover: rgba(124, 58, 237, 0.45);
        --card-shadow: 0 12px 34px -8px rgba(67, 56, 202, 0.10), 0 2px 8px -2px rgba(67, 56, 202, 0.05);
        --card-hover-shadow: 0 18px 40px -8px rgba(99, 102, 241, 0.18);

        --text-title: #1e1b4b;
        --text-body: #312e81;
        --text-muted: #5b5f87;
        --text-subtle: #6b7280;

        --logo-bg: linear-gradient(135deg, #eef2ff 0%, #f3e8ff 100%);
        --logo-border: rgba(129, 140, 248, 0.45);
        --logo-shadow: 0 4px 14px rgba(99, 102, 241, 0.16);
        --brand-ai: linear-gradient(90deg, #4f46e5 0%, #9333ea 100%);

        --input-bg: #f8f9ff;
        --input-border: #dce1f9;
        --input-border-hover: #7c3aed;
        --input-text: #1e1b4b;
        --input-placeholder: #818cf8;
        --input-focus-ring: rgba(124, 58, 237, 0.18);
        --pill-shadow: 0 2px 6px rgba(67, 56, 202, 0.04);

        --stepper-bg: #eef2ff;
        --stepper-border: #d8defa;
        --stepper-text: #312e81;
        --stepper-hover-bg: #e0e7ff;
        --clear-x-bg: #eef2ff;
        --clear-x-text: #6366f1;

        --cta-bg: linear-gradient(90deg, #3b82f6 0%, #6366f1 50%, #9333ea 100%);
        --cta-text: #ffffff;
        --cta-shadow: 0 10px 24px rgba(99, 102, 241, 0.34);
        --cta-hover-shadow: 0 14px 30px rgba(147, 51, 234, 0.42);

        --sec-btn-bg: rgba(255, 255, 255, 0.92);
        --sec-btn-border: #c7d2fe;
        --sec-btn-text: #4338ca;
        --sec-btn-hover-bg: #eef2ff;
        --sec-btn-hover-border: #6366f1;
        --sec-btn-hover-text: #312e81;

        --notice-bg: linear-gradient(90deg, rgba(238, 242, 255, 0.94) 0%, rgba(243, 232, 255, 0.90) 100%);
        --notice-border: rgba(165, 180, 252, 0.65);
        --notice-text: #3730a3;
        --notice-strong: #1e1b4b;
        --notice-icon-bg: #4f46e5;

        --range-bg: #eef0ff;
        --range-border: #dde2fc;
        --range-text: #4f46e5;

        --tag-bg: #ecfdf5;
        --tag-border: #a7f3d0;
        --tag-text: #047857;

        --hero-ready-bg: linear-gradient(135deg, #eef2ff 0%, #f3e8ff 100%);
        --hero-approved-bg: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
        --hero-rejected-bg: linear-gradient(135deg, #fef2f2 0%, #ffe4e6 100%);
        --hero-warn-bg: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%);

        --tile-income-bg: #eef2ff;
        --tile-income-border: #dce1f9;
        --tile-risk-low-bg: #ecfdf5;
        --tile-risk-low-border: #a7f3d0;
        --tile-risk-mod-bg: #fffbeb;
        --tile-risk-mod-border: #fde68a;
        --tile-risk-high-bg: #fef2f2;
        --tile-risk-high-border: #fecaca;
        --tile-lti-bg: #fff5f2;
        --tile-lti-border: #fed7cd;
        --tile-cs-bg: #f3f0ff;
        --tile-cs-border: #ddd6fe;

        --insight-bg: #f4f5ff;
        --insight-border: #dce1f9;

        --approved-bg: #dcfce7;
        --approved-border: #86efac;
        --approved-text: #15803d;

        --rejected-bg: #fee2e2;
        --rejected-border: #fca5a5;
        --rejected-text: #dc2626;

        --ready-bg: #eef2ff;
        --ready-border: #c7d2fe;
        --ready-text: #4f46e5;

        --warn-bg: #fef3c7;
        --warn-border: #fcd34d;
        --warn-text: #b45309;

        --table-th-bg: #eef2ff;
        --table-td-bg: #ffffff;
        --table-td-alt: #f8f9ff;
    }

    /* =====================================================
       DESIGN TOKENS: DARK MODE (DEVICE SETTING OR STREAMLIT)
       ===================================================== */
    @media (prefers-color-scheme: dark) {
        :root:not([data-theme="light"]) {
            --bg-base: #0c1021;
            --bg-mesh:
                radial-gradient(ellipse 75% 45% at 15% 0%, rgba(99, 102, 241, 0.20) 0%, transparent 58%),
                radial-gradient(ellipse 70% 45% at 88% 8%, rgba(147, 51, 234, 0.18) 0%, transparent 56%),
                radial-gradient(ellipse 80% 45% at 50% 100%, rgba(59, 130, 246, 0.14) 0%, transparent 60%);
            --card-bg: rgba(19, 25, 48, 0.92);
            --card-inner: #18203c;
            --card-border: #2a3458;
            --card-border-hover: rgba(139, 92, 246, 0.55);
            --card-shadow: 0 16px 38px -6px rgba(0, 0, 0, 0.52);
            --card-hover-shadow: 0 20px 44px -6px rgba(0, 0, 0, 0.65), 0 0 24px rgba(124, 58, 237, 0.14);

            --text-title: #f8fafc;
            --text-body: #e2e8f0;
            --text-muted: #a5b4fc;
            --text-subtle: #94a3b8;

            --logo-bg: linear-gradient(135deg, rgba(79, 70, 229, 0.28), rgba(147, 51, 234, 0.24));
            --logo-border: rgba(139, 92, 246, 0.45);
            --logo-shadow: 0 4px 18px rgba(99, 102, 241, 0.26);
            --brand-ai: linear-gradient(90deg, #818cf8 0%, #c084fc 100%);

            --input-bg: #11172d;
            --input-border: #2e3a62;
            --input-border-hover: #8b5cf6;
            --input-text: #f8fafc;
            --input-placeholder: #64748b;
            --input-focus-ring: rgba(139, 92, 246, 0.28);
            --pill-shadow: 0 2px 8px rgba(0, 0, 0, 0.25);

            --stepper-bg: #1e284a;
            --stepper-border: #364575;
            --stepper-text: #e0e7ff;
            --stepper-hover-bg: #312e81;
            --clear-x-bg: #1e284a;
            --clear-x-text: #a5b4fc;

            --cta-bg: linear-gradient(90deg, #3b82f6 0%, #6366f1 50%, #9333ea 100%);
            --cta-text: #ffffff;
            --cta-shadow: 0 10px 24px rgba(99, 102, 241, 0.36);
            --cta-hover-shadow: 0 14px 30px rgba(147, 51, 234, 0.46);

            --sec-btn-bg: #18203c;
            --sec-btn-border: #2e3a62;
            --sec-btn-text: #c7d2fe;
            --sec-btn-hover-bg: #232e54;
            --sec-btn-hover-border: #818cf8;
            --sec-btn-hover-text: #ffffff;

            --notice-bg: linear-gradient(90deg, rgba(49, 46, 129, 0.45), rgba(88, 28, 135, 0.32));
            --notice-border: rgba(129, 140, 248, 0.35);
            --notice-text: #c7d2fe;
            --notice-strong: #f8fafc;
            --notice-icon-bg: #6366f1;

            --range-bg: #1b2447;
            --range-border: #2e3b6e;
            --range-text: #a5b4fc;

            --tag-bg: rgba(16, 185, 129, 0.15);
            --tag-border: rgba(52, 211, 153, 0.35);
            --tag-text: #34d399;

            --hero-ready-bg: linear-gradient(135deg, rgba(49, 46, 129, 0.42), rgba(88, 28, 135, 0.30));
            --hero-approved-bg: linear-gradient(135deg, rgba(6, 78, 59, 0.55), rgba(16, 185, 129, 0.22));
            --hero-rejected-bg: linear-gradient(135deg, rgba(127, 29, 29, 0.55), rgba(225, 29, 72, 0.22));
            --hero-warn-bg: linear-gradient(135deg, rgba(120, 53, 15, 0.55), rgba(217, 119, 6, 0.22));

            --tile-income-bg: #17213e;
            --tile-income-border: #2b3863;
            --tile-risk-low-bg: rgba(6, 78, 59, 0.35);
            --tile-risk-low-border: rgba(52, 211, 153, 0.35);
            --tile-risk-mod-bg: rgba(120, 53, 15, 0.35);
            --tile-risk-mod-border: rgba(251, 191, 36, 0.35);
            --tile-risk-high-bg: rgba(127, 29, 29, 0.35);
            --tile-risk-high-border: rgba(248, 113, 113, 0.35);
            --tile-lti-bg: rgba(124, 45, 18, 0.30);
            --tile-lti-border: rgba(251, 146, 60, 0.32);
            --tile-cs-bg: rgba(76, 29, 149, 0.32);
            --tile-cs-border: rgba(167, 139, 250, 0.34);

            --insight-bg: #17203d;
            --insight-border: #2b3761;

            --approved-bg: rgba(16, 185, 129, 0.18);
            --approved-border: #10b981;
            --approved-text: #34d399;

            --rejected-bg: rgba(239, 68, 68, 0.18);
            --rejected-border: #ef4444;
            --rejected-text: #fca5a5;

            --ready-bg: rgba(99, 102, 241, 0.20);
            --ready-border: #6366f1;
            --ready-text: #a5b4fc;

            --warn-bg: rgba(245, 158, 11, 0.18);
            --warn-border: #f59e0b;
            --warn-text: #fde047;

            --table-th-bg: #141a33;
            --table-td-bg: #11172d;
            --table-td-alt: #18203c;
        }
    }

    [data-theme="dark"] {
        --bg-base: #0c1021 !important;
        --bg-mesh:
            radial-gradient(ellipse 75% 45% at 15% 0%, rgba(99, 102, 241, 0.20) 0%, transparent 58%),
            radial-gradient(ellipse 70% 45% at 88% 8%, rgba(147, 51, 234, 0.18) 0%, transparent 56%),
            radial-gradient(ellipse 80% 45% at 50% 100%, rgba(59, 130, 246, 0.14) 0%, transparent 60%) !important;
        --card-bg: rgba(19, 25, 48, 0.92) !important;
        --card-inner: #18203c !important;
        --card-border: #2a3458 !important;
        --card-border-hover: rgba(139, 92, 246, 0.55) !important;
        --card-shadow: 0 16px 38px -6px rgba(0, 0, 0, 0.52) !important;
        --card-hover-shadow: 0 20px 44px -6px rgba(0, 0, 0, 0.65), 0 0 24px rgba(124, 58, 237, 0.14) !important;

        --text-title: #f8fafc !important;
        --text-body: #e2e8f0 !important;
        --text-muted: #a5b4fc !important;
        --text-subtle: #94a3b8 !important;

        --logo-bg: linear-gradient(135deg, rgba(79, 70, 229, 0.28), rgba(147, 51, 234, 0.24)) !important;
        --logo-border: rgba(139, 92, 246, 0.45) !important;
        --logo-shadow: 0 4px 18px rgba(99, 102, 241, 0.26) !important;
        --brand-ai: linear-gradient(90deg, #818cf8 0%, #c084fc 100%) !important;

        --input-bg: #11172d !important;
        --input-border: #2e3a62 !important;
        --input-border-hover: #8b5cf6 !important;
        --input-text: #f8fafc !important;
        --input-placeholder: #64748b !important;
        --input-focus-ring: rgba(139, 92, 246, 0.28) !important;
        --pill-shadow: 0 2px 8px rgba(0, 0, 0, 0.25) !important;

        --stepper-bg: #1e284a !important;
        --stepper-border: #364575 !important;
        --stepper-text: #e0e7ff !important;
        --stepper-hover-bg: #312e81 !important;
        --clear-x-bg: #1e284a !important;
        --clear-x-text: #a5b4fc !important;

        --cta-bg: linear-gradient(90deg, #3b82f6 0%, #6366f1 50%, #9333ea 100%) !important;
        --cta-text: #ffffff !important;
        --cta-shadow: 0 10px 24px rgba(99, 102, 241, 0.36) !important;
        --cta-hover-shadow: 0 14px 30px rgba(147, 51, 234, 0.46) !important;

        --sec-btn-bg: #18203c !important;
        --sec-btn-border: #2e3a62 !important;
        --sec-btn-text: #c7d2fe !important;
        --sec-btn-hover-bg: #232e54 !important;
        --sec-btn-hover-border: #818cf8 !important;
        --sec-btn-hover-text: #ffffff !important;

        --notice-bg: linear-gradient(90deg, rgba(49, 46, 129, 0.45), rgba(88, 28, 135, 0.32)) !important;
        --notice-border: rgba(129, 140, 248, 0.35) !important;
        --notice-text: #c7d2fe !important;
        --notice-strong: #f8fafc !important;
        --notice-icon-bg: #6366f1 !important;

        --range-bg: #1b2447 !important;
        --range-border: #2e3b6e !important;
        --range-text: #a5b4fc !important;

        --tag-bg: rgba(16, 185, 129, 0.15) !important;
        --tag-border: rgba(52, 211, 153, 0.35) !important;
        --tag-text: #34d399 !important;

        --hero-ready-bg: linear-gradient(135deg, rgba(49, 46, 129, 0.42), rgba(88, 28, 135, 0.30)) !important;
        --hero-approved-bg: linear-gradient(135deg, rgba(6, 78, 59, 0.55), rgba(16, 185, 129, 0.22)) !important;
        --hero-rejected-bg: linear-gradient(135deg, rgba(127, 29, 29, 0.55), rgba(225, 29, 72, 0.22)) !important;
        --hero-warn-bg: linear-gradient(135deg, rgba(120, 53, 15, 0.55), rgba(217, 119, 6, 0.22)) !important;

        --tile-income-bg: #17213e !important;
        --tile-income-border: #2b3863 !important;
        --tile-risk-low-bg: rgba(6, 78, 59, 0.35) !important;
        --tile-risk-low-border: rgba(52, 211, 153, 0.35) !important;
        --tile-risk-mod-bg: rgba(120, 53, 15, 0.35) !important;
        --tile-risk-mod-border: rgba(251, 191, 36, 0.35) !important;
        --tile-risk-high-bg: rgba(127, 29, 29, 0.35) !important;
        --tile-risk-high-border: rgba(248, 113, 113, 0.35) !important;
        --tile-lti-bg: rgba(124, 45, 18, 0.30) !important;
        --tile-lti-border: rgba(251, 146, 60, 0.32) !important;
        --tile-cs-bg: rgba(76, 29, 149, 0.32) !important;
        --tile-cs-border: rgba(167, 139, 250, 0.34) !important;

        --insight-bg: #17203d !important;
        --insight-border: #2b3761 !important;

        --approved-bg: rgba(16, 185, 129, 0.18) !important;
        --approved-border: #10b981 !important;
        --approved-text: #34d399 !important;

        --rejected-bg: rgba(239, 68, 68, 0.18) !important;
        --rejected-border: #ef4444 !important;
        --rejected-text: #fca5a5 !important;

        --ready-bg: rgba(99, 102, 241, 0.20) !important;
        --ready-border: #6366f1 !important;
        --ready-text: #a5b4fc !important;

        --warn-bg: rgba(245, 158, 11, 0.18) !important;
        --warn-border: #f59e0b !important;
        --warn-text: #fde047 !important;

        --table-th-bg: #141a33 !important;
        --table-td-bg: #11172d !important;
        --table-td-alt: #18203c !important;
    }

    /* Global Font: Roboto */
    html,
    body,
    [data-testid="stAppViewContainer"],
    [data-testid="stApp"],
    .stApp,
    button,
    input,
    select,
    span,
    div {
        font-family: 'Roboto', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }

    html,
    body,
    [data-testid="stAppViewContainer"],
    [data-testid="stApp"],
    .stApp {
        background-color: var(--bg-base) !important;
        background-image: var(--bg-mesh) !important;
        background-attachment: fixed !important;
        color: var(--text-body) !important;
        transition: background-color 0.25s ease, color 0.25s ease !important;
    }

    header[data-testid="stHeader"] {
        background: transparent !important;
        height: 1.1rem !important;
    }
    [data-testid="stToolbar"],
    section[data-testid="stSidebar"] {
        display: none !important;
    }

    .block-container {
        max-width: 1380px !important;
        padding: 0.7rem 1.25rem 1.5rem !important;
        margin: 0 auto !important;
    }

    /* =====================================================
       HEADER & ORIGINAL LOGO
       ===================================================== */
    .app-brand-container {
        display: flex;
        align-items: center;
        gap: 0.8rem;
    }
    .app-logo-badge {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 46px;
        height: 46px;
        background: var(--logo-bg);
        border: 1.5px solid var(--logo-border);
        border-radius: 14px;
        box-shadow: var(--logo-shadow);
        font-size: 1.45rem;
        flex-shrink: 0;
        transition: transform 0.25s ease;
    }
    .app-brand-container:hover .app-logo-badge {
        transform: rotate(-4deg) scale(1.05);
    }
    .app-brand-title {
        font-size: 1.58rem;
        font-weight: 900;
        letter-spacing: -0.02em;
        margin: 0 !important;
        line-height: 1.08 !important;
        color: var(--text-title) !important;
        -webkit-text-fill-color: var(--text-title) !important;
    }
    .app-brand-ai {
        background: var(--brand-ai);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 900;
    }
    .app-brand-subtitle {
        font-size: 0.78rem;
        font-weight: 500;
        color: var(--text-muted) !important;
        margin-top: 2px !important;
        line-height: 1.2 !important;
    }

    /* =====================================================
       IMPORTANT NOTICE PILL BAR
       ===================================================== */
    .highlighted-notice-bar {
        background: var(--notice-bg);
        border: 1px solid var(--notice-border);
        border-radius: 16px;
        padding: 0.65rem 1.15rem;
        font-size: 0.78rem;
        color: var(--notice-text) !important;
        line-height: 1.45;
        margin: 0.45rem 0 0.9rem;
        display: flex;
        align-items: center;
        gap: 0.75rem;
        box-shadow: var(--pill-shadow);
        transition: all 0.22s ease;
    }
    .highlighted-notice-bar:hover {
        box-shadow: var(--card-hover-shadow);
    }
    .notice-badge-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        color: var(--notice-strong) !important;
        font-size: 0.73rem;
        font-weight: 800;
        letter-spacing: 0.03em;
        text-transform: uppercase;
        white-space: nowrap;
        flex-shrink: 0;
        padding-right: 0.75rem;
        border-right: 1.5px solid var(--notice-border);
    }
    .notice-icon-dot {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 20px;
        height: 20px;
        border-radius: 50%;
        background: var(--notice-icon-bg);
        color: #ffffff;
        -webkit-text-fill-color: #ffffff;
        font-size: 0.72rem;
        font-weight: 900;
    }
    .notice-text-content strong {
        color: var(--notice-strong) !important;
        font-weight: 700;
    }

    /* =====================================================
       MAIN CARDS & EQUAL-HEIGHT DESKTOP GRID
       ===================================================== */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: var(--card-bg) !important;
        backdrop-filter: blur(18px) !important;
        -webkit-backdrop-filter: blur(18px) !important;
        border: 1.5px solid var(--card-border) !important;
        border-radius: 20px !important;
        box-shadow: var(--card-shadow) !important;
        padding: 1.2rem 1.3rem !important;
        transition: border-color 0.25s ease, box-shadow 0.25s ease !important;
    }
    div[data-testid="stVerticalBlockBorderWrapper"]:hover {
        border-color: var(--card-border-hover) !important;
        box-shadow: var(--card-hover-shadow) !important;
    }

    @media (min-width: 769px) {
        div[data-testid="stHorizontalBlock"]:has(.result-header-box) {
            align-items: stretch !important;
        }
        div[data-testid="stHorizontalBlock"]:has(.result-header-box) > div[data-testid="stColumn"] {
            display: flex !important;
            flex-direction: column !important;
        }
        div[data-testid="stHorizontalBlock"]:has(.result-header-box) > div[data-testid="stColumn"] > div[data-testid="stVerticalBlock"] {
            flex: 1 !important;
            display: flex !important;
            flex-direction: column !important;
        }
        div[data-testid="stHorizontalBlock"]:has(.result-header-box) > div[data-testid="stColumn"] div[data-testid="stVerticalBlockBorderWrapper"] {
            flex: 1 !important;
            height: 100% !important;
        }
    }

    /* Section Header */
    .sec-head {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 0.9rem;
        padding-bottom: 0.65rem;
        border-bottom: 1px dashed var(--card-border);
    }
    .sec-title {
        font-size: 0.95rem;
        font-weight: 700;
        color: var(--text-title);
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
    }
    .sec-tag {
        font-size: 0.72rem;
        font-weight: 700;
        color: var(--tag-text);
        background: var(--tag-bg);
        border: 1px solid var(--tag-border);
        padding: 4px 11px;
        border-radius: 999px;
        white-space: nowrap;
    }

    /* Field Labels & Centered Range Badges */
    .field-label-row {
        display: flex !important;
        align-items: center !important;
        justify-content: space-between !important;
        gap: 6px;
        margin-bottom: 5px !important;
        width: 100% !important;
    }
    .field-label-text {
        color: var(--text-title) !important;
        -webkit-text-fill-color: var(--text-title) !important;
        font-size: 0.77rem;
        font-weight: 700;
        line-height: 1.2;
        display: inline-flex;
        align-items: center;
        gap: 4px;
    }
    .saas-micro-alert {
        display: inline-flex !important;
        align-items: center !important;
        gap: 3px !important;
        font-size: 0.64rem !important;
        font-weight: 700 !important;
        padding: 1.5px 6px !important;
        border-radius: 999px !important;
        background: var(--rejected-bg) !important;
        color: var(--rejected-text) !important;
        border: 1px solid var(--rejected-border) !important;
        white-space: nowrap !important;
    }
    .field-range-below {
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        margin-top: 2px !important;
        margin-bottom: 0.6rem !important;
        width: 100% !important;
    }
    .range-pill-center {
        background: var(--range-bg);
        color: var(--range-text);
        border: 1px solid var(--range-border);
        font-weight: 600;
        padding: 2px 10px;
        border-radius: 999px;
        font-size: 0.64rem;
        letter-spacing: 0.01em;
        white-space: nowrap;
        max-width: 100%;
        overflow: hidden;
        text-overflow: ellipsis;
    }
    .range-pill-center.error-tag {
        background: var(--rejected-bg) !important;
        color: var(--rejected-text) !important;
        border: 1px solid var(--rejected-border) !important;
        font-weight: 700 !important;
    }

    /* Hide native Streamlit labels */
    label[data-testid="stWidgetLabel"],
    div[data-testid="stWidgetLabel"],
    div[data-testid="stSelectbox"] label,
    div[data-testid="stNumberInput"] label,
    div[data-testid="stInputInstructions"] {
        display: none !important;
        height: 0 !important;
        margin: 0 !important;
        padding: 0 !important;
    }

    div[data-testid="element-container"]:has(.field-label-row) {
        margin-bottom: 2px !important;
    }
    div[data-testid="element-container"]:has(div[data-testid="stNumberInput"]),
    div[data-testid="element-container"]:has(div[data-testid="stSelectbox"]) {
        margin-top: 0 !important;
        margin-bottom: 2px !important;
    }
    div[data-testid="element-container"]:has(.field-range-below) {
        margin-top: 0 !important;
        margin-bottom: 0.25rem !important;
    }

    /* =====================================================
       NUMBER INPUT PILLS + INLINE CROSS (✕) BESIDE (-) (+)
       ===================================================== */
    div[class*="st-key-pill_"] {
        position: relative !important;
        margin-bottom: 3px !important;
    }
    div[class*="st-key-pill_"] > div[data-testid="stVerticalBlock"] {
        position: relative !important;
        gap: 0 !important;
    }
    /* Position the ✕ button cleanly inside the input pill, right beside (-) */
    div[class*="st-key-pill_"] div[data-testid="stVerticalBlock"] > div:last-child {
        position: absolute !important;
        right: 68px !important;
        top: 50% !important;
        transform: translateY(-50%) !important;
        width: 24px !important;
        height: 24px !important;
        min-width: 24px !important;
        max-width: 24px !important;
        margin: 0 !important;
        padding: 0 !important;
        z-index: 10 !important;
    }
    div[class*="st-key-pill_"] div[data-testid="stVerticalBlock"] > div:last-child button {
        width: 24px !important;
        height: 24px !important;
        min-width: 24px !important;
        min-height: 24px !important;
        padding: 0 !important;
        margin: 0 !important;
        border-radius: 50% !important;
        border: 1px solid var(--stepper-border) !important;
        background: var(--clear-x-bg) !important;
        color: var(--clear-x-text) !important;
        -webkit-text-fill-color: var(--clear-x-text) !important;
        font-size: 0.68rem !important;
        font-weight: 700 !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        box-shadow: none !important;
        line-height: 1 !important;
        cursor: pointer !important;
        transition: all 0.15s ease !important;
    }
    div[class*="st-key-pill_"] div[data-testid="stVerticalBlock"] > div:last-child button:hover {
        background: var(--rejected-bg) !important;
        border-color: var(--rejected-border) !important;
        color: var(--rejected-text) !important;
        -webkit-text-fill-color: var(--rejected-text) !important;
        transform: scale(1.08) !important;
    }

    div[data-testid="stNumberInputContainer"] {
        display: flex !important;
        flex-direction: row !important;
        align-items: center !important;
        background: var(--input-bg) !important;
        background-color: var(--input-bg) !important;
        border: 1.5px solid var(--input-border) !important;
        border-radius: 14px !important;
        height: 44px !important;
        min-height: 44px !important;
        padding: 0 !important;
        overflow: hidden !important;
        box-shadow: var(--pill-shadow) !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease, transform 0.2s ease !important;
    }
    div[data-testid="stNumberInputContainer"]:hover {
        border-color: var(--input-border-hover) !important;
        transform: translateY(-1px);
    }
    div[data-testid="stNumberInputContainer"]:focus-within {
        border-color: var(--input-border-hover) !important;
        box-shadow: 0 0 0 3px var(--input-focus-ring) !important;
    }

    div[data-testid="stNumberInput"] div[data-baseweb="input"],
    div[data-testid="stNumberInput"] div[data-baseweb="input"] > div {
        background: transparent !important;
        background-color: transparent !important;
        border: none !important;
        box-shadow: none !important;
        height: 100% !important;
        min-height: 100% !important;
        display: flex !important;
        align-items: center !important;
        flex: 1 !important;
    }

    div[data-testid="stNumberInput"] input {
        font-family: 'Roboto', sans-serif !important;
        font-size: 0.87rem !important;
        font-weight: 700 !important;
        color: var(--input-text) !important;
        -webkit-text-fill-color: var(--input-text) !important;
        background: transparent !important;
        padding: 0 34px 0 12px !important;
        height: 100% !important;
        line-height: normal !important;
    }
    div[data-testid="stNumberInput"] input::placeholder {
        color: var(--input-placeholder) !important;
        -webkit-text-fill-color: var(--input-placeholder) !important;
        font-weight: 400 !important;
        font-size: 0.82rem !important;
    }

    /* Centered Modern Circular (-) and (+) Steppers */
    div[data-testid="stNumberInputContainer"] > div:not([data-baseweb="input"]),
    div[data-testid="stNumberInputContainer"] [role="group"],
    div[data-testid="stNumberInput"] div:has(> button[data-testid="stNumberInputStepDown"]) {
        display: flex !important;
        flex-direction: row !important;
        align-items: center !important;
        justify-content: center !important;
        align-self: stretch !important;
        height: 100% !important;
        background: transparent !important;
        border-left: none !important;
        padding: 0 8px 0 2px !important;
        gap: 4px !important;
        margin: 0 !important;
        flex-shrink: 0 !important;
    }

    button[data-testid="stNumberInputStepDown"],
    button[data-testid="stNumberInputStepUp"],
    div[data-testid="stNumberInputContainer"] button {
        background: var(--stepper-bg) !important;
        border: 1px solid var(--stepper-border) !important;
        color: var(--stepper-text) !important;
        -webkit-text-fill-color: var(--stepper-text) !important;
        border-radius: 50% !important;
        height: 26px !important;
        width: 26px !important;
        min-height: 26px !important;
        min-width: 26px !important;
        margin: 0 !important;
        padding: 0 !important;
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
        align-self: center !important;
        line-height: 1 !important;
        cursor: pointer !important;
        transition: all 0.15s ease !important;
    }
    button[data-testid="stNumberInputStepDown"]:hover,
    button[data-testid="stNumberInputStepUp"]:hover,
    div[data-testid="stNumberInputContainer"] button:hover {
        background: var(--stepper-hover-bg) !important;
        border-color: var(--input-border-hover) !important;
        transform: scale(1.06);
    }
    div[data-testid="stNumberInputContainer"] button svg {
        width: 11px !important;
        height: 11px !important;
        fill: var(--stepper-text) !important;
        color: var(--stepper-text) !important;
    }

    /* =====================================================
       SELECTBOXES (MATCHING PILL DESIGN)
       ===================================================== */
    div[data-testid="stSelectbox"] [data-baseweb="select"] {
        background: var(--input-bg) !important;
        background-color: var(--input-bg) !important;
        border: 1.5px solid var(--input-border) !important;
        border-radius: 14px !important;
        height: 44px !important;
        min-height: 44px !important;
        display: flex !important;
        align-items: center !important;
        padding: 0 12px !important;
        box-shadow: var(--pill-shadow) !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease, transform 0.2s ease !important;
    }
    div[data-testid="stSelectbox"] [data-baseweb="select"] > div,
    div[data-testid="stSelectbox"] [data-baseweb="select"] > div > div,
    div[data-testid="stSelectbox"] [data-baseweb="select"] [role="combobox"] {
        background: transparent !important;
        background-color: transparent !important;
        border: none !important;
        box-shadow: none !important;
        height: 100% !important;
        min-height: 100% !important;
        display: flex !important;
        align-items: center !important;
        padding: 0 !important;
    }
    div[data-testid="stSelectbox"] [data-baseweb="select"]:hover {
        border-color: var(--input-border-hover) !important;
        transform: translateY(-1px);
    }
    div[data-testid="stSelectbox"] [data-baseweb="select"]:focus-within,
    div[data-testid="stSelectbox"] [data-baseweb="select"][aria-expanded="true"] {
        border-color: var(--input-border-hover) !important;
        box-shadow: 0 0 0 3px var(--input-focus-ring) !important;
    }

    div[data-testid="stSelectbox"] [data-baseweb="select"] span {
        font-family: 'Roboto', sans-serif !important;
        font-size: 0.86rem !important;
        font-weight: 600 !important;
        color: var(--input-text) !important;
        -webkit-text-fill-color: var(--input-text) !important;
    }
    div[data-testid="stSelectbox"] [data-testid="stSelectboxPlaceholder"],
    div[data-testid="stSelectbox"] [data-baseweb="placeholder"] {
        color: var(--input-placeholder) !important;
        -webkit-text-fill-color: var(--input-placeholder) !important;
        font-size: 0.82rem !important;
        font-weight: 400 !important;
    }
    div[data-testid="stSelectbox"] svg {
        fill: var(--text-muted) !important;
        color: var(--text-muted) !important;
    }

    /* Selectbox Dropdown Popup */
    div[data-baseweb="popover"],
    div[data-baseweb="menu"],
    ul[role="listbox"] {
        background-color: var(--card-bg) !important;
        backdrop-filter: blur(18px) !important;
        border: 1.5px solid var(--card-border) !important;
        border-radius: 14px !important;
    }
    li[role="option"],
    div[role="option"] {
        color: var(--input-text) !important;
        -webkit-text-fill-color: var(--input-text) !important;
        font-weight: 500 !important;
        font-size: 0.84rem !important;
        border-radius: 8px !important;
    }
    li[role="option"]:hover,
    li[role="option"][aria-selected="true"] {
        background: var(--range-bg) !important;
        color: var(--range-text) !important;
        -webkit-text-fill-color: var(--range-text) !important;
        font-weight: 700 !important;
    }

    /* =====================================================
       BUTTONS (PILL GRADIENT CTA & TOP CLEAR PILL)
       ===================================================== */
    div.stButton > button[kind="primary"],
    button[data-testid="baseButton-primary"],
    button[data-testid="stBaseButton-primary"] {
        background: var(--cta-bg) !important;
        color: var(--cta-text) !important;
        -webkit-text-fill-color: var(--cta-text) !important;
        border: none !important;
        border-radius: 999px !important;
        height: 48px !important;
        min-height: 48px !important;
        font-size: 0.96rem !important;
        font-weight: 700 !important;
        letter-spacing: 0.01em !important;
        position: relative !important;
        overflow: hidden !important;
        box-shadow: var(--cta-shadow) !important;
        transition: all 0.24s ease !important;
        margin-top: 0.65rem !important;
    }
    div.stButton > button[kind="primary"]::after,
    button[data-testid="baseButton-primary"]::after {
        content: "";
        position: absolute;
        top: 0;
        left: -100%;
        width: 55%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.30), transparent);
        transition: left 0.55s ease;
    }
    div.stButton > button[kind="primary"]:hover,
    button[data-testid="baseButton-primary"]:hover {
        transform: translateY(-2px) !important;
        box-shadow: var(--cta-hover-shadow) !important;
        filter: brightness(1.06) !important;
    }
    div.stButton > button[kind="primary"]:hover::after,
    button[data-testid="baseButton-primary"]:hover::after {
        left: 135%;
    }

    .clear-btn-wrap button {
        background: var(--sec-btn-bg) !important;
        color: var(--sec-btn-text) !important;
        -webkit-text-fill-color: var(--sec-btn-text) !important;
        border: 1.5px solid var(--sec-btn-border) !important;
        border-radius: 999px !important;
        height: 40px !important;
        font-size: 0.82rem !important;
        font-weight: 700 !important;
        box-shadow: var(--pill-shadow) !important;
        transition: all 0.2s ease !important;
    }
    .clear-btn-wrap button:hover {
        background: var(--sec-btn-hover-bg) !important;
        border-color: var(--sec-btn-hover-border) !important;
        color: var(--sec-btn-hover-text) !important;
        -webkit-text-fill-color: var(--sec-btn-hover-text) !important;
        transform: translateY(-1px) !important;
    }

    /* =====================================================
       RIGHT COLUMN: HERO SCORECARD + KEY DETAILS TILES
       ===================================================== */
    .result-header-box {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding-bottom: 0.65rem;
        margin-bottom: 0.85rem;
        border-bottom: 1px dashed var(--card-border);
    }
    .result-title-text {
        font-size: 0.95rem;
        font-weight: 700;
        color: var(--text-title);
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
    }
    .status-pill {
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.7rem;
        font-weight: 700;
        letter-spacing: 0.03em;
        text-transform: uppercase;
    }
    .status-approved { background: var(--approved-bg); color: var(--approved-text); border: 1px solid var(--approved-border); }
    .status-rejected { background: var(--rejected-bg); color: var(--rejected-text); border: 1px solid var(--rejected-border); }
    .status-ready { background: var(--ready-bg); color: var(--ready-text); border: 1px solid var(--ready-border); }
    .status-warn { background: var(--warn-bg); color: var(--warn-text); border: 1px solid var(--warn-border); }

    .hero-score-box {
        border-radius: 16px;
        padding: 1.15rem 1rem;
        text-align: center;
        margin-bottom: 0.9rem;
        border: 1.5px solid var(--card-border);
        transition: all 0.22s ease;
    }
    .hero-score-box.ready { background: var(--hero-ready-bg); }
    .hero-score-box.approved { background: var(--hero-approved-bg); border-color: var(--approved-border); }
    .hero-score-box.rejected { background: var(--hero-rejected-bg); border-color: var(--rejected-border); }
    .hero-score-box.warn { background: var(--hero-warn-bg); border-color: var(--warn-border); }
    .hero-score-box:hover { transform: scale(1.01); }

    .hero-badge-circle {
        width: 44px;
        height: 44px;
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 1.25rem;
        font-weight: 900;
        color: #ffffff;
        margin-bottom: 0.45rem;
        box-shadow: 0 6px 14px rgba(0, 0, 0, 0.14);
    }
    .big-pct {
        font-size: 2.45rem;
        font-weight: 900;
        line-height: 1.05;
        letter-spacing: -0.03em;
    }
    .pct-caption {
        font-size: 0.76rem;
        color: var(--text-muted);
        font-weight: 500;
        margin-top: 0.35rem;
        margin-bottom: 0.65rem;
    }
    .track {
        height: 8px;
        background: rgba(148, 163, 184, 0.24);
        border-radius: 999px;
        overflow: hidden;
        margin-top: 0.65rem;
    }
    .fill {
        height: 100%;
        border-radius: 999px;
        transition: width 0.45s cubic-bezier(0.4, 0, 0.2, 1);
    }

    .key-details-heading {
        font-size: 0.78rem;
        font-weight: 700;
        color: var(--text-title);
        margin-bottom: 0.55rem;
        display: flex;
        align-items: center;
        gap: 0.4rem;
    }
    .mini-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 0.65rem;
        margin-bottom: 0.85rem;
    }
    .mini-tile {
        border-radius: 14px;
        padding: 0.72rem 0.85rem;
        border: 1px solid var(--card-border);
        transition: all 0.2s ease;
    }
    .mini-tile:hover {
        transform: translateY(-2px);
        box-shadow: var(--pill-shadow);
    }
    .mini-tile.income { background: var(--tile-income-bg); border-color: var(--tile-income-border); }
    .mini-tile.risk-low { background: var(--tile-risk-low-bg); border-color: var(--tile-risk-low-border); }
    .mini-tile.risk-mod { background: var(--tile-risk-mod-bg); border-color: var(--tile-risk-mod-border); }
    .mini-tile.risk-high { background: var(--tile-risk-high-bg); border-color: var(--tile-risk-high-border); }
    .mini-tile.lti { background: var(--tile-lti-bg); border-color: var(--tile-lti-border); }
    .mini-tile.cs { background: var(--tile-cs-bg); border-color: var(--tile-cs-border); }

    .mini-k {
        font-size: 0.67rem;
        font-weight: 500;
        color: var(--text-muted);
        display: flex;
        align-items: center;
        gap: 0.35rem;
    }
    .mini-v {
        font-size: 0.96rem;
        font-weight: 700;
        color: var(--text-title);
        margin-top: 0.25rem;
    }

    .model-footer {
        background: var(--insight-bg);
        border: 1px solid var(--insight-border);
        border-radius: 14px;
        padding: 0.8rem 0.95rem;
        font-size: 0.74rem;
        color: var(--text-muted);
        line-height: 1.48;
        display: flex;
        align-items: flex-start;
        gap: 0.6rem;
    }
    .insight-icon {
        font-size: 1.05rem;
        line-height: 1.2;
        flex-shrink: 0;
    }
    .model-footer strong {
        color: var(--text-title);
        font-weight: 700;
    }

    /* Expander & Table */
    div[data-testid="stExpander"] {
        border: 1px solid var(--card-border) !important;
        border-radius: 14px !important;
        background: var(--card-inner) !important;
        margin-top: 0.45rem !important;
    }
    div[data-testid="stExpander"] summary {
        font-size: 0.79rem !important;
        font-weight: 700 !important;
        color: var(--text-title) !important;
        padding: 0.45rem 0.75rem !important;
    }

    .table-responsive-box {
        overflow-x: auto;
        border-radius: 10px;
        border: 1px solid var(--card-border);
        margin-top: 0.4rem;
    }
    .adaptive-custom-table {
        width: 100%;
        border-collapse: collapse;
        font-size: 0.75rem;
        text-align: left;
    }
    .adaptive-custom-table th {
        background: var(--table-th-bg);
        color: var(--text-title);
        font-weight: 700;
        padding: 0.48rem 0.7rem;
        border-bottom: 1px solid var(--card-border);
    }
    .adaptive-custom-table td {
        background: var(--table-td-bg);
        color: var(--text-body);
        padding: 0.45rem 0.7rem;
        border-bottom: 1px solid var(--card-border);
        font-weight: 500;
    }
    .adaptive-custom-table tr:nth-child(even) td {
        background: var(--table-td-alt);
    }

    /* =====================================================
       MOBILE & TABLET RESPONSIVENESS
       ===================================================== */
    @media (max-width: 768px) {
        .block-container {
            padding: 0.45rem 0.75rem 1.5rem !important;
        }
        .app-brand-title {
            font-size: 1.32rem !important;
        }
        .app-brand-subtitle {
            font-size: 0.72rem !important;
        }
        .highlighted-notice-bar {
            flex-direction: column;
            align-items: flex-start;
            gap: 0.4rem;
            font-size: 0.73rem;
            padding: 0.65rem 0.9rem;
        }
        .notice-badge-pill {
            border-right: none;
            padding-right: 0;
        }
        div[data-testid="stVerticalBlockBorderWrapper"] {
            padding: 0.95rem 0.85rem !important;
            border-radius: 16px !important;
            margin-bottom: 0.75rem !important;
        }
        .clear-btn-wrap button,
        div[data-testid="stButton"] > button[kind="primary"] {
            width: 100% !important;
        }
        .big-pct {
            font-size: 2.1rem !important;
        }
        .mini-grid {
            gap: 0.5rem !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# LOAD MODEL, SCALER, ENCODERS & IMPUTERS
# =========================================================

@st.cache_resource
def load_artifacts():
    model = joblib.load("model.pkl")
    scaler = joblib.load("scaler.pkl")
    ohe = joblib.load("encoder.pkl")
    education_encoder = joblib.load("education_encoder.pkl")
    try:
        num_imp = joblib.load("num_imputer.pkl")
    except Exception:
        num_imp = None
    try:
        cat_imp = joblib.load("cat_imputer.pkl")
    except Exception:
        cat_imp = None
    return model, scaler, ohe, education_encoder, num_imp, cat_imp


try:
    model, scaler, ohe, education_encoder, num_imp, cat_imp = load_artifacts()
except Exception as e:
    st.error(f"Error loading model artifacts: {e}")
    st.stop()


def get_imputer_defaults(_num_imp, _cat_imp):
    defaults = {
        "Age": 40,
        "Dependents": 1,
        "Existing_Loans": 2,
        "Collateral_Value": 24803.0,
        "Marital_Status": "Married",
        "Loan_Purpose": "Business",
        "Property_Area": "Urban",
        "Education_Level": "Graduate",
        "Gender": "Male",
        "Employer_Category": "Private",
    }
    if _num_imp is not None and hasattr(_num_imp, "feature_names_in_"):
        num_map = dict(zip(_num_imp.feature_names_in_, _num_imp.statistics_))
        if "Age" in num_map:
            defaults["Age"] = int(round(float(num_map["Age"])))
        if "Dependents" in num_map:
            defaults["Dependents"] = int(round(float(num_map["Dependents"])))
        if "Existing_Loans" in num_map:
            defaults["Existing_Loans"] = int(round(float(num_map["Existing_Loans"])))
        if "Collateral_Value" in num_map:
            defaults["Collateral_Value"] = round(float(num_map["Collateral_Value"]), 2)
    if _cat_imp is not None and hasattr(_cat_imp, "feature_names_in_"):
        cat_map = dict(zip(_cat_imp.feature_names_in_, _cat_imp.statistics_))
        for col in [
            "Marital_Status",
            "Loan_Purpose",
            "Property_Area",
            "Education_Level",
            "Gender",
            "Employer_Category",
        ]:
            if col in cat_map:
                defaults[col] = str(cat_map[col])
    return defaults


DEFAULTS = get_imputer_defaults(num_imp, cat_imp)


# =========================================================
# CLEAR CALLBACKS (INDIVIDUAL FIELD & CLEAR ALL)
# =========================================================

def clear_single_field(field_key):
    st.session_state[field_key] = None


def clear_all():
    for key in [
        "applicant_income",
        "coapplicant_income",
        "savings",
        "loan_amount",
        "credit_score",
        "dti_ratio",
        "loan_term",
        "employment_status",
    ]:
        st.session_state[key] = None

    st.session_state["age"] = DEFAULTS["Age"]
    st.session_state["dependents"] = DEFAULTS["Dependents"]
    st.session_state["existing_loans"] = DEFAULTS["Existing_Loans"]
    st.session_state["collateral_value"] = DEFAULTS["Collateral_Value"]
    st.session_state["gender"] = DEFAULTS["Gender"]
    st.session_state["marital_status"] = DEFAULTS["Marital_Status"]
    st.session_state["education_level"] = DEFAULTS["Education_Level"]
    st.session_state["loan_purpose"] = DEFAULTS["Loan_Purpose"]
    st.session_state["property_area"] = DEFAULTS["Property_Area"]
    st.session_state["employer_category"] = DEFAULTS["Employer_Category"]


# =========================================================
# HEADER (ORIGINAL LOGO + SUBHEADING) & IMPORTANT NOTICE
# =========================================================

head_col1, head_col2 = st.columns([5.8, 1.4], vertical_alignment="center")

with head_col1:
    render_html(
        """
        <div class="app-brand-container">
            <div class="app-logo-badge">🏦</div>
            <div>
                <h1 class="app-brand-title">CreditWise <span class="app-brand-ai">AI</span></h1>
                <div class="app-brand-subtitle">Data-Driven Loan Approval Prediction</div>
            </div>
        </div>
        """
    )

with head_col2:
    st.markdown('<div class="clear-btn-wrap">', unsafe_allow_html=True)
    st.button(
        "↻ Clear All",
        key="clear_button",
        on_click=clear_all,
        use_container_width=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

render_html(
    """
    <div class="highlighted-notice-bar">
        <span class="notice-badge-pill">
            <span class="notice-icon-dot">i</span> IMPORTANT NOTICE
        </span>
        <div class="notice-text-content">
            This is a <strong>machine-learning estimate</strong> based on historical data. It is for educational purposes only and <strong>does not guarantee</strong> actual loan approval or rejection. Final decisions are made by the relevant financial institution.
        </div>
    </div>
    """
)


# =========================================================
# HELPER FUNCTIONS FOR FORM LABELS, RANGE PILLS & CLEARABLE INPUT
# =========================================================

def render_field_header(icon, label_text, is_invalid=False, alert_msg=""):
    alert_html = (
        f'<span class="saas-micro-alert">⚠️ {alert_msg}</span>'
        if (is_invalid and alert_msg)
        else ""
    )
    render_html(
        f"""
        <div class="field-label-row">
            <span class="field-label-text">{icon} {label_text}</span>
            {alert_html}
        </div>
        """
    )


def render_range_footer(range_text, is_invalid=False, error_text=""):
    if is_invalid and error_text:
        render_html(
            f'<div class="field-range-below"><span class="range-pill-center error-tag">⚠️ {error_text}</span></div>'
        )
    else:
        render_html(
            f'<div class="field-range-below"><span class="range-pill-center">RANGE : {range_text}</span></div>'
        )


def render_options_footer(options_text):
    render_html(
        f'<div class="field-range-below"><span class="range-pill-center">OPTIONS : {options_text}</span></div>'
    )


def clearable_number_input(label, key, step, placeholder, fmt=None):
    with st.container(key=f"pill_{key}"):
        kwargs = {
            "label": label,
            "value": None,
            "step": step,
            "placeholder": placeholder,
            "key": key,
            "label_visibility": "collapsed",
        }
        if fmt is not None:
            kwargs["format"] = fmt
        val = st.number_input(**kwargs)
        st.button(
            "✕",
            key=f"clr_{key}",
            on_click=clear_single_field,
            args=(key,),
            help=f"Clear {label}",
        )
    return val


# =========================================================
# MAIN 2-COLUMN DASHBOARD
# =========================================================

form_col, result_col = st.columns([1.75, 1.05], gap="medium")

with form_col:
    with st.container(border=True):
        render_html(
            """
            <div class="sec-head">
                <span class="sec-title">👤 Core Financial &amp; Loan Inputs</span>
                <span class="sec-tag">🌿 8 Essential Fields</span>
            </div>
            """
        )

        # Row 1: Applicant Income | Coapplicant Income | Savings
        r1c1, r1c2, r1c3 = st.columns(3)
        with r1c1:
            curr_val = st.session_state.get("applicant_income")
            is_inv = curr_val is not None and curr_val < 0
            render_field_header("🪙", "Applicant Income (Monthly) (₹)", is_inv, "Must be ≥ 0")
            applicant_income = clearable_number_input(
                "Applicant Income (Monthly) (₹)",
                key="applicant_income",
                step=500.0,
                placeholder="Enter monthly income",
                fmt="%.2f",
            )
            render_range_footer("≥ ₹0", is_inv, "Must be ≥ ₹0")

        with r1c2:
            curr_val = st.session_state.get("coapplicant_income")
            is_inv = curr_val is not None and curr_val < 0
            render_field_header("👥", "Coapplicant Income (Monthly) (₹)", is_inv, "Must be ≥ 0")
            coapplicant_income = clearable_number_input(
                "Coapplicant Income (Monthly) (₹)",
                key="coapplicant_income",
                step=500.0,
                placeholder="0 if none",
                fmt="%.2f",
            )
            render_range_footer("≥ ₹0 (0 if none)", is_inv, "Must be ≥ ₹0")

        with r1c3:
            curr_val = st.session_state.get("savings")
            is_inv = curr_val is not None and curr_val < 0
            render_field_header("💰", "Savings (₹)", is_inv, "Must be ≥ 0")
            savings = clearable_number_input(
                "Savings (₹)",
                key="savings",
                step=500.0,
                placeholder="Enter savings",
                fmt="%.2f",
            )
            render_range_footer("≥ ₹0", is_inv, "Must be ≥ ₹0")

        # Row 2: Loan Amount | Credit Score | DTI Ratio
        r2c1, r2c2, r2c3 = st.columns(3)
        with r2c1:
            curr_val = st.session_state.get("loan_amount")
            is_inv = curr_val is not None and curr_val <= 0
            render_field_header("💵", "Loan Amount (₹)", is_inv, "Must be > 0")
            loan_amount = clearable_number_input(
                "Loan Amount (₹)",
                key="loan_amount",
                step=500.0,
                placeholder="Enter loan amount",
                fmt="%.2f",
            )
            render_range_footer("> ₹0", is_inv, "Must be > ₹0")

        with r2c2:
            curr_val = st.session_state.get("credit_score")
            is_inv = curr_val is not None and (curr_val < 550.0 or curr_val > 799.0)
            render_field_header("🎯", "Credit Score", is_inv, "550–799 Only")
            credit_score = clearable_number_input(
                "Credit Score",
                key="credit_score",
                step=1.0,
                placeholder="550 – 799",
                fmt="%.0f",
            )
            render_range_footer("550 – 799", is_inv, "Allowed: 550 – 799")

        with r2c3:
            curr_val = st.session_state.get("dti_ratio")
            is_inv = curr_val is not None and (curr_val < 0.0 or curr_val > 1.0)
            render_field_header("📊", "DTI Ratio (Debt-to-Income)", is_inv, "0.00–1.00 Only")
            dti_ratio = clearable_number_input(
                "DTI Ratio (Debt-to-Income)",
                key="dti_ratio",
                step=0.01,
                placeholder="E.g. 0.30",
                fmt="%.2f",
            )
            render_range_footer("0.00 – 1.00 • E.g. 0.30", is_inv, "Allowed: 0.00 – 1.00")

        # Row 3: Loan Term | Employment Status
        r3c1, r3c2 = st.columns(2)
        with r3c1:
            render_field_header("📅", "Loan Term (Months)")
            loan_term = st.selectbox(
                "Loan Term (Months)",
                [12, 24, 36, 48, 60, 72, 84],
                index=None,
                placeholder="Select loan term (months)",
                key="loan_term",
                label_visibility="collapsed"
            )
            render_options_footer("12 / 24 / 36 / 48 / 60 / 72 / 84 Months")

        with r3c2:
            render_field_header("💼", "Employment Status")
            employment_status = st.selectbox(
                "Employment Status",
                ["Salaried", "Self-employed", "Contract", "Unemployed"],
                index=None,
                placeholder="Select employment status",
                key="employment_status",
                label_visibility="collapsed"
            )
            render_options_footer("Salaried / Self-emp. / Contract / Unemp.")

        # Optional Profile Details Expander (Pre-filled with SimpleImputer defaults)
        with st.expander("⚙️ Optional Profile Details (Pre-filled with Dataset Defaults)", expanded=False):
            o1, o2, o3 = st.columns(3)
            with o1:
                curr_val = st.session_state.get("age", DEFAULTS["Age"])
                is_inv = curr_val is not None and (curr_val < 21 or curr_val > 59)
                render_field_header("🎂", "Age (In Years)", is_inv, "21–59 Yrs Only")
                age = st.number_input(
                    "Age (In Years)",
                    value=DEFAULTS["Age"],
                    step=1,
                    key="age",
                    label_visibility="collapsed"
                )
                render_range_footer("21 – 59 Years", is_inv, "Allowed: 21 – 59 Years")

            with o2:
                curr_val = st.session_state.get("dependents", DEFAULTS["Dependents"])
                is_inv = curr_val is not None and (curr_val < 0 or curr_val > 3)
                render_field_header("👨‍👩‍👧", "Dependents", is_inv, "0–3 Only")
                dependents = st.number_input(
                    "Dependents",
                    value=DEFAULTS["Dependents"],
                    step=1,
                    key="dependents",
                    label_visibility="collapsed"
                )
                render_range_footer("0 – 3 Dependents", is_inv, "Allowed: 0 – 3")

            with o3:
                curr_val = st.session_state.get("existing_loans", DEFAULTS["Existing_Loans"])
                is_inv = curr_val is not None and (curr_val < 0 or curr_val > 4)
                render_field_header("📄", "Existing Loans", is_inv, "0–4 Only")
                existing_loans = st.number_input(
                    "Existing Loans",
                    value=DEFAULTS["Existing_Loans"],
                    step=1,
                    key="existing_loans",
                    label_visibility="collapsed"
                )
                render_range_footer("0 – 4 Active Loans", is_inv, "Allowed: 0 – 4")

            o4, o5, o6 = st.columns(3)
            with o4:
                curr_val = st.session_state.get("collateral_value", DEFAULTS["Collateral_Value"])
                is_inv = curr_val is not None and curr_val < 0
                render_field_header("🏠", "Collateral Value (₹)", is_inv, "Must be ≥ 0")
                collateral_value = st.number_input(
                    "Collateral Value (₹)",
                    value=DEFAULTS["Collateral_Value"],
                    step=500.0,
                    key="collateral_value",
                    label_visibility="collapsed"
                )
                render_range_footer("≥ ₹0", is_inv, "Must be ≥ ₹0")

            with o5:
                gender_opts = ["Female", "Male"]
                gender_idx = gender_opts.index(DEFAULTS["Gender"]) if DEFAULTS["Gender"] in gender_opts else 1
                render_field_header("⚧", "Gender")
                gender = st.selectbox(
                    "Gender",
                    gender_opts,
                    index=gender_idx,
                    key="gender",
                    label_visibility="collapsed"
                )
                render_options_footer("Female / Male")

            with o6:
                marital_opts = ["Married", "Single"]
                marital_idx = marital_opts.index(DEFAULTS["Marital_Status"]) if DEFAULTS["Marital_Status"] in marital_opts else 0
                render_field_header("💍", "Marital Status")
                marital_status = st.selectbox(
                    "Marital Status",
                    marital_opts,
                    index=marital_idx,
                    key="marital_status",
                    label_visibility="collapsed"
                )
                render_options_footer("Married / Single")

            o7, o8, o9 = st.columns(3)
            with o7:
                edu_opts = ["Graduate", "Not Graduate"]
                edu_idx = edu_opts.index(DEFAULTS["Education_Level"]) if DEFAULTS["Education_Level"] in edu_opts else 0
                render_field_header("🎓", "Education Level")
                education_level = st.selectbox(
                    "Education Level",
                    edu_opts,
                    index=edu_idx,
                    key="education_level",
                    label_visibility="collapsed"
                )
                render_options_footer("Graduate / Not Graduate")

            with o8:
                purpose_opts = ["Business", "Car", "Education", "Home", "Personal"]
                purpose_idx = purpose_opts.index(DEFAULTS["Loan_Purpose"]) if DEFAULTS["Loan_Purpose"] in purpose_opts else 0
                render_field_header("🎯", "Loan Purpose")
                loan_purpose = st.selectbox(
                    "Loan Purpose",
                    purpose_opts,
                    index=purpose_idx,
                    key="loan_purpose",
                    label_visibility="collapsed"
                )
                render_options_footer("Business / Car / Edu. / Home / Personal")

            with o9:
                area_opts = ["Rural", "Semiurban", "Urban"]
                area_idx = area_opts.index(DEFAULTS["Property_Area"]) if DEFAULTS["Property_Area"] in area_opts else 2
                render_field_header("📍", "Property Area")
                property_area = st.selectbox(
                    "Property Area",
                    area_opts,
                    index=area_idx,
                    key="property_area",
                    label_visibility="collapsed"
                )
                render_options_footer("Rural / Semiurban / Urban")

            emp_cat_opts = ["Business", "Government", "MNC", "Private", "Unemployed"]
            emp_cat_idx = emp_cat_opts.index(DEFAULTS["Employer_Category"]) if DEFAULTS["Employer_Category"] in emp_cat_opts else 3
            render_field_header("🏢", "Employer Category")
            employer_category = st.selectbox(
                "Employer Category",
                emp_cat_opts,
                index=emp_cat_idx,
                key="employer_category",
                label_visibility="collapsed"
            )
            render_options_footer("Business / Government / MNC / Private / Unemployed")

        predict_button = st.button(
            "✨  Predict Loan Approval  →",
            type="primary",
            use_container_width=True
        )


# =========================================================
# LIVE SNAPSHOT CALCULATIONS FOR RIGHT COLUMN
# =========================================================

core_inputs = [
    applicant_income,
    coapplicant_income,
    savings,
    loan_amount,
    credit_score,
    dti_ratio,
    loan_term,
    employment_status,
]
filled_count = sum(1 for v in core_inputs if v is not None)
completion_pct = (filled_count / 8.0) * 100.0

if applicant_income is not None or coapplicant_income is not None:
    tot_income_val = max(0.0, (applicant_income or 0.0)) + max(0.0, (coapplicant_income or 0.0))
    tot_income_str = f"₹{tot_income_val:,.0f}"
else:
    tot_income_val = 0.0
    tot_income_str = "—"

if loan_amount is not None and loan_amount > 0 and tot_income_val > 0:
    lti_str = f"{(loan_amount / tot_income_val):.2f}x"
else:
    lti_str = "—"

if credit_score is not None and 550 <= credit_score <= 799:
    if credit_score >= 720:
        cs_str = f"{credit_score:.0f} • Prime"
    elif credit_score >= 650:
        cs_str = f"{credit_score:.0f} • Fair"
    else:
        cs_str = f"{credit_score:.0f} • Low"
else:
    cs_str = "—"


# =========================================================
# RIGHT COLUMN: PREDICTION RESULT CARD (PRECISION FOCUSED)
# =========================================================

with result_col:
    with st.container(border=True):
        if not predict_button:
            render_html(
                f"""
                <div class="result-header-box">
                    <span class="result-title-text">📊 Prediction Result</span>
                    <span class="status-pill status-ready">● Ready</span>
                </div>

                <div class="hero-score-box ready">
                    <div class="hero-badge-circle" style="background: linear-gradient(135deg, #3b82f6, #7c3aed);">⚡</div>
                    <div class="big-pct" style="color: var(--ready-text);">{filled_count}/8</div>
                    <div class="pct-caption">Core Inputs Completed • Click Predict When Ready</div>
                    <div class="track">
                        <div class="fill" style="width: {max(6.0, completion_pct):.1f}%; background: var(--cta-bg);"></div>
                    </div>
                </div>

                <div class="key-details-heading">📋 Key Details</div>
                <div class="mini-grid">
                    <div class="mini-tile income">
                        <div class="mini-k">💳 Total Monthly Income</div>
                        <div class="mini-v">{tot_income_str}</div>
                    </div>
                    <div class="mini-tile risk-mod">
                        <div class="mini-k">🛡️ Risk Level</div>
                        <div class="mini-v" style="color: var(--text-subtle);">PENDING</div>
                    </div>
                    <div class="mini-tile lti">
                        <div class="mini-k">％ Loan-to-Income</div>
                        <div class="mini-v">{lti_str}</div>
                    </div>
                    <div class="mini-tile cs">
                        <div class="mini-k">🏦 Credit Standing</div>
                        <div class="mini-v">{cs_str}</div>
                    </div>
                </div>

                <div class="model-footer">
                    <span class="insight-icon">💡</span>
                    <div>
                        <strong>Model Ready:</strong> Optimized for high <strong>Precision (81.13%)</strong> to minimize risky false approvals using your 8 core inputs &amp; dataset defaults. <em>GaussianNB</em>
                    </div>
                </div>
                """
            )
        else:
            # Validation Check
            missing = []
            if applicant_income is None: missing.append("Applicant Income")
            if coapplicant_income is None: missing.append("Coapplicant Income")
            if savings is None: missing.append("Savings")
            if loan_amount is None: missing.append("Loan Amount")
            if credit_score is None: missing.append("Credit Score")
            if dti_ratio is None: missing.append("DTI Ratio")
            if loan_term is None: missing.append("Loan Term")
            if employment_status is None: missing.append("Employment Status")

            out_of_range = []
            if applicant_income is not None and applicant_income < 0:
                out_of_range.append("Applicant Income (≥ ₹0)")
            if coapplicant_income is not None and coapplicant_income < 0:
                out_of_range.append("Coapplicant Income (≥ ₹0)")
            if savings is not None and savings < 0:
                out_of_range.append("Savings (≥ ₹0)")
            if loan_amount is not None and loan_amount <= 0:
                out_of_range.append("Loan Amount (> ₹0)")
            if credit_score is not None and (credit_score < 550.0 or credit_score > 799.0):
                out_of_range.append("Credit Score (550 – 799)")
            if dti_ratio is not None and (dti_ratio < 0.0 or dti_ratio > 1.0):
                out_of_range.append("DTI Ratio (0.00 – 1.00)")
            if age is not None and (age < 21 or age > 59):
                out_of_range.append("Age (21 – 59)")
            if dependents is not None and (dependents < 0 or dependents > 3):
                out_of_range.append("Dependents (0 – 3)")
            if existing_loans is not None and (existing_loans < 0 or existing_loans > 4):
                out_of_range.append("Existing Loans (0 – 4)")
            if collateral_value is not None and collateral_value < 0:
                out_of_range.append("Collateral Value (≥ ₹0)")

            if missing or out_of_range:
                issue_count = len(missing) + len(out_of_range)
                missing_pills = "".join(
                    [
                        f'<span style="display:inline-block; background:var(--warn-bg); color:var(--warn-text); border:1px solid var(--warn-border); border-radius:999px; padding:2px 9px; font-size:0.71rem; font-weight:700; margin:2px 4px 2px 0;">{f}</span>'
                        for f in missing
                    ]
                )
                range_pills = "".join(
                    [
                        f'<span style="display:inline-block; background:var(--rejected-bg); color:var(--rejected-text); border:1px solid var(--rejected-border); border-radius:999px; padding:2px 9px; font-size:0.71rem; font-weight:700; margin:2px 4px 2px 0;">{f}</span>'
                        for f in out_of_range
                    ]
                )
                details_html = ""
                if missing:
                    details_html += f'<div style="font-size:0.74rem; font-weight:700; color:var(--warn-text); margin-bottom:4px;">Missing ({len(missing)}):</div><div style="margin-bottom:8px;">{missing_pills}</div>'
                if out_of_range:
                    details_html += f'<div style="font-size:0.74rem; font-weight:700; color:var(--rejected-text); margin-bottom:4px;">Out of Range ({len(out_of_range)}):</div><div>{range_pills}</div>'

                render_html(
                    f"""
                    <div class="result-header-box">
                        <span class="result-title-text">📊 Prediction Result</span>
                        <span class="status-pill status-warn">⚠️ Check Inputs</span>
                    </div>

                    <div class="hero-score-box warn">
                        <div class="hero-badge-circle" style="background: #f59e0b;">!</div>
                        <div class="big-pct" style="color: var(--warn-text);">{issue_count} Issue{"s" if issue_count > 1 else ""}</div>
                        <div class="pct-caption">Form Validation Required</div>
                    </div>

                    <div style="background:var(--card-inner); border:1px solid var(--warn-border); border-radius:14px; padding:0.85rem; margin-bottom:0.85rem;">
                        {details_html}
                    </div>

                    <div class="model-footer">
                        <span class="insight-icon">💡</span>
                        <div>
                            <strong>Validation Check:</strong> Correct the highlighted fields on the left and click <em>Predict Loan Approval</em> again.
                        </div>
                    </div>
                    """
                )
            else:
                # Run Exact Training ML Pipeline
                input_df = pd.DataFrame({
                    "Applicant_Income": [float(applicant_income)],
                    "Coapplicant_Income": [float(coapplicant_income)],
                    "Employment_Status": [employment_status],
                    "Age": [float(age)],
                    "Marital_Status": [marital_status],
                    "Dependents": [float(dependents)],
                    "Credit_Score": [float(credit_score)],
                    "Existing_Loans": [float(existing_loans)],
                    "DTI_Ratio": [float(dti_ratio)],
                    "Savings": [float(savings)],
                    "Collateral_Value": [float(collateral_value)],
                    "Loan_Amount": [float(loan_amount)],
                    "Loan_Term": [float(loan_term)],
                    "Loan_Purpose": [loan_purpose],
                    "Property_Area": [property_area],
                    "Education_Level": [education_level],
                    "Gender": [gender],
                    "Employer_Category": [employer_category],
                })

                # Encode Education_Level
                input_df["Education_Level"] = education_encoder.transform(
                    input_df["Education_Level"]
                )

                # One-Hot Encoding
                categorical_columns = [
                    "Employment_Status",
                    "Marital_Status",
                    "Loan_Purpose",
                    "Property_Area",
                    "Gender",
                    "Employer_Category",
                ]
                encoded = ohe.transform(input_df[categorical_columns])
                encoded_df = pd.DataFrame(
                    encoded,
                    columns=ohe.get_feature_names_out(categorical_columns),
                    index=input_df.index,
                )
                input_df = pd.concat(
                    [input_df.drop(columns=categorical_columns), encoded_df],
                    axis=1,
                )

                # Feature Engineering (compatible with both train_model.py & code.ipynb)
                input_df["DTI_Ratio_sq"] = input_df["DTI_Ratio"] ** 2
                input_df["Credit_Score_sq"] = input_df["Credit_Score"] ** 2
                input_df["Applicant_Income_log"] = np.log1p(input_df["Applicant_Income"])

                if hasattr(scaler, "feature_names_in_"):
                    expected_features = list(scaler.feature_names_in_)
                    missing_features = [
                        f for f in expected_features if f not in input_df.columns
                    ]
                    if missing_features:
                        st.error("Model input mismatch detected.")
                        st.caption("Missing: " + ", ".join(missing_features))
                        st.stop()
                    input_df = input_df[expected_features]

                # Scale & Predict
                input_scaled = scaler.transform(input_df)
                prediction = model.predict(input_scaled)[0]
                probabilities = model.predict_proba(input_scaled)[0]

                if prediction == 1:
                    approval_index = list(model.classes_).index(1)
                    approval_prob = probabilities[approval_index] * 100

                    if approval_prob >= 80:
                        risk_label, risk_color, risk_tile = "Low Risk", "var(--approved-text)", "risk-low"
                    elif approval_prob >= 60:
                        risk_label, risk_color, risk_tile = "Moderate", "var(--warn-text)", "risk-mod"
                    else:
                        risk_label, risk_color, risk_tile = "Higher Risk", "var(--rejected-text)", "risk-high"

                    render_html(
                        f"""
                        <div class="result-header-box">
                            <span class="result-title-text">📊 Prediction Result</span>
                            <span class="status-pill status-approved">✓ Approved</span>
                        </div>

                        <div class="hero-score-box approved">
                            <div class="hero-badge-circle" style="background: linear-gradient(135deg, #10b981, #059669);">✓</div>
                            <div class="big-pct" style="color: var(--approved-text);">{approval_prob:.2f}%</div>
                            <div class="pct-caption">Estimated Approval Probability</div>
                            <span class="status-pill status-approved">✓ {risk_label}</span>
                        </div>

                        <div class="key-details-heading">📋 Key Details</div>
                        <div class="mini-grid">
                            <div class="mini-tile income">
                                <div class="mini-k">💳 Total Monthly Income</div>
                                <div class="mini-v">{tot_income_str}</div>
                            </div>
                            <div class="mini-tile {risk_tile}">
                                <div class="mini-k">🛡️ Risk Level</div>
                                <div class="mini-v" style="color: {risk_color};">{risk_label}</div>
                            </div>
                            <div class="mini-tile lti">
                                <div class="mini-k">％ Loan-to-Income</div>
                                <div class="mini-v">{lti_str}</div>
                            </div>
                            <div class="mini-tile cs">
                                <div class="mini-k">🏦 Credit Standing</div>
                                <div class="mini-v">{cs_str}</div>
                            </div>
                        </div>

                        <div class="model-footer">
                            <span class="insight-icon">💡</span>
                            <div>
                                <strong>Model Insight:</strong> Strong financial parameters and creditworthiness indicate a favorable approval outcome. <em>GaussianNB &bull; 81.13% Precision</em>
                            </div>
                        </div>
                        """
                    )
                else:
                    rejection_index = list(model.classes_).index(0)
                    rejection_prob = probabilities[rejection_index] * 100

                    if rejection_prob >= 80:
                        risk_label, risk_color, risk_tile = "High Risk", "var(--rejected-text)", "risk-high"
                    elif rejection_prob >= 60:
                        risk_label, risk_color, risk_tile = "Moderate", "var(--warn-text)", "risk-mod"
                    else:
                        risk_label, risk_color, risk_tile = "Lower Risk", "var(--approved-text)", "risk-low"

                    render_html(
                        f"""
                        <div class="result-header-box">
                            <span class="result-title-text">📊 Prediction Result</span>
                            <span class="status-pill status-rejected">✕ Not Approved</span>
                        </div>

                        <div class="hero-score-box rejected">
                            <div class="hero-badge-circle" style="background: linear-gradient(135deg, #f87171, #dc2626);">✕</div>
                            <div class="big-pct" style="color: var(--rejected-text);">{rejection_prob:.2f}%</div>
                            <div class="pct-caption">Estimated Non-Approval Probability</div>
                            <span class="status-pill status-rejected">⚠️ {risk_label}</span>
                        </div>

                        <div class="key-details-heading">📋 Key Details</div>
                        <div class="mini-grid">
                            <div class="mini-tile income">
                                <div class="mini-k">💳 Total Monthly Income</div>
                                <div class="mini-v">{tot_income_str}</div>
                            </div>
                            <div class="mini-tile {risk_tile}">
                                <div class="mini-k">⚠️ Risk Level</div>
                                <div class="mini-v" style="color: {risk_color};">{risk_label}</div>
                            </div>
                            <div class="mini-tile lti">
                                <div class="mini-k">％ Loan-to-Income</div>
                                <div class="mini-v">{lti_str}</div>
                            </div>
                            <div class="mini-tile cs">
                                <div class="mini-k">🏦 Credit Standing</div>
                                <div class="mini-v">{cs_str}</div>
                            </div>
                        </div>

                        <div class="model-footer">
                            <span class="insight-icon">💡</span>
                            <div>
                                <strong>Risk Insight:</strong> Higher debt-to-income ratio, loan burden, or credit profile increases non-approval likelihood. <em>GaussianNB &bull; 81.13% Precision</em>
                            </div>
                        </div>
                        """
                    )

                with st.expander("👁 View Submitted Information", expanded=False):
                    render_html(
                        f"""
                        <div class="table-responsive-box">
                            <table class="adaptive-custom-table">
                                <thead>
                                    <tr><th>Field</th><th>Value</th></tr>
                                </thead>
                                <tbody>
                                    <tr><td>Applicant Income (Monthly)</td><td>₹{applicant_income:,.2f}</td></tr>
                                    <tr><td>Coapplicant Income (Monthly)</td><td>₹{coapplicant_income:,.2f}</td></tr>
                                    <tr><td>Savings</td><td>₹{savings:,.2f}</td></tr>
                                    <tr><td>Loan Amount</td><td>₹{loan_amount:,.2f}</td></tr>
                                    <tr><td>Credit Score</td><td>{credit_score:.0f}</td></tr>
                                    <tr><td>DTI Ratio</td><td>{dti_ratio * 100:.1f}% ({dti_ratio:.2f})</td></tr>
                                    <tr><td>Loan Term</td><td>{loan_term} Months</td></tr>
                                    <tr><td>Employment Status</td><td>{employment_status}</td></tr>
                                    <tr><td>Age (Optional)</td><td>{age} Years</td></tr>
                                    <tr><td>Dependents (Optional)</td><td>{dependents}</td></tr>
                                    <tr><td>Existing Loans (Optional)</td><td>{existing_loans}</td></tr>
                                    <tr><td>Collateral Value (Optional)</td><td>₹{collateral_value:,.2f}</td></tr>
                                    <tr><td>Gender (Optional)</td><td>{gender}</td></tr>
                                    <tr><td>Marital Status (Optional)</td><td>{marital_status}</td></tr>
                                    <tr><td>Education Level (Optional)</td><td>{education_level}</td></tr>
                                    <tr><td>Loan Purpose (Optional)</td><td>{loan_purpose}</td></tr>
                                    <tr><td>Property Area (Optional)</td><td>{property_area}</td></tr>
                                    <tr><td>Employer Category (Optional)</td><td>{employer_category}</td></tr>
                                </tbody>
                            </table>
                        </div>
                        """
                    )