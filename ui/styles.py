
import streamlit as st


def load_css():

    st.markdown(
        """
        <style>

        /* =================================
           GLOBAL STYLING
        ================================= */

        @import url(
            'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
        );

        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }

        .stApp {
            background:
                radial-gradient(
                    circle at 10% 0%,
                    rgba(74, 100, 220, 0.12),
                    transparent 35%
                ),
                #0B1020;

            color: #F4F6FC;
        }

        /* =================================
           HIDE DEFAULT STREAMLIT ELEMENTS
        ================================= */

        #MainMenu {
            visibility: hidden;
        }

        footer {
            visibility: hidden;
        }

        header[data-testid="stHeader"] {
            background: transparent;
        }

        /* =================================
           MAIN CONTENT
        ================================= */

        .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 1250px;
        }

        /* =================================
           SIDEBAR
        ================================= */

        [data-testid="stSidebar"] {
            background: #10182B;
            border-right: 1px solid rgba(255,255,255,0.07);
        }

        [data-testid="stSidebar"] > div {
            padding-top: 2rem;
        }

        /* =================================
           HEADINGS
        ================================= */

        h1, h2, h3 {
            color: #F4F6FC !important;
            font-weight: 700 !important;
            letter-spacing: -0.7px;
        }

        p, label {
            color: #AAB5CC;
        }

        /* =================================
           GLASS CARDS
        ================================= */

        .glass-card {
            background: rgba(24, 34, 57, 0.78);
            border: 1px solid rgba(255,255,255,0.09);
            border-radius: 18px;
            padding: 24px;

            box-shadow:
                0 10px 35px rgba(0,0,0,0.18);

            backdrop-filter: blur(14px);
            transition: all 0.25s ease;
        }

        .glass-card:hover {
            border-color: rgba(98,139,255,0.45);
            transform: translateY(-2px);
        }

        /* =================================
           BRANDING
        ================================= */

        .brand {
            font-size: 25px;
            font-weight: 800;
            letter-spacing: -1px;
            color: #FFFFFF;
        }

        .brand-accent {
            color: #7597FF;
        }

        .muted-text {
            color: #8996B0;
            font-size: 13px;
        }

        /* =================================
           PRIMARY BUTTONS
        ================================= */

        .stButton > button {
            background: linear-gradient(
                110deg,
                #527AFF,
                #855EFF
            );

            color: white;
            border: none;
            border-radius: 10px;
            padding: 0.65rem 1.2rem;
            font-weight: 600;

            transition: all 0.2s ease;
        }

        .stButton > button:hover {
            border: none;
            color: white;
            box-shadow:
                0 5px 20px rgba(98,139,255,0.35);

            transform: translateY(-1px);
        }

        /* =================================
           INPUT FIELDS
        ================================= */

        .stTextInput input,
        .stPasswordInput input {
            background: #151F35;
            color: #FFFFFF;
            border: 1px solid #2A3856;
            border-radius: 10px;
        }

        .stTextInput input:focus,
        .stPasswordInput input:focus {
            border-color: #7597FF;
            box-shadow: 0 0 0 1px #7597FF;
        }

        /* =================================
           CHAT MESSAGES
        ================================= */

        [data-testid="stChatMessage"] {
            background: rgba(24,34,57,0.75);
            border: 1px solid rgba(255,255,255,0.06);
            border-radius: 16px;
            padding: 15px;
            margin-bottom: 12px;
        }

        [data-testid="stChatInput"] {
            border: 1px solid #344366;
            border-radius: 15px;
        }

        /* =================================
           METRIC CARDS
        ================================= */

        [data-testid="stMetric"] {
            background: #151F35;
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 14px;
            padding: 18px;
        }

        [data-testid="stMetricValue"] {
            color: #FFFFFF;
        }

        /* =================================
           TABS
        ================================= */

        .stTabs [data-baseweb="tab-list"] {
            gap: 20px;
            background: transparent;
        }

        .stTabs [data-baseweb="tab"] {
            color: #AAB5CC;
        }

        .stTabs [aria-selected="true"] {
            color: #7597FF !important;
        }

        /* =================================
           DIVIDERS
        ================================= */

        hr {
            border-color: rgba(255,255,255,0.08);
        }

        </style>
        """,
        unsafe_allow_html=True
    )
