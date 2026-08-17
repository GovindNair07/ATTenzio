import streamlit as st

def style_background_home():
    st.markdown("""
        <style>
                .stApp {
                    background: radial-gradient(circle at 20% 20%, rgba(99, 102, 241, 0.15) 0%, transparent 40%),
                                radial-gradient(circle at 80% 80%, rgba(236, 72, 153, 0.15) 0%, transparent 40%),
                                linear-gradient(135deg, #090b11 0%, #030406 100%) !important;
                }

                .stApp div[data-testid="stColumn"] {
                    background: rgba(255, 255, 255, 0.025) !important;
                    border: 1px solid rgba(255, 255, 255, 0.06) !important;
                    backdrop-filter: blur(24px) !important;
                    -webkit-backdrop-filter: blur(24px) !important;
                    padding: 2.5rem !important;
                    border-radius: 24px !important;
                    box-shadow: 0 10px 40px -10px rgba(0, 0, 0, 0.5) !important;
                    transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1) !important;
                }

                .stApp div[data-testid="stColumn"]:hover {
                    border-color: rgba(168, 85, 247, 0.4) !important;
                    box-shadow: 0 20px 40px -5px rgba(168, 85, 247, 0.15) !important;
                    transform: translateY(-6px) !important;
                    background: rgba(255, 255, 255, 0.04) !important;
                }
        </style>  
        """, unsafe_allow_html=True)

def style_background_dashboard():
    st.markdown("""
        <style>
                .stApp {
                    background: radial-gradient(circle at 50% 0%, rgba(139, 92, 246, 0.1) 0%, transparent 50%),
                                linear-gradient(135deg, #05070c 0%, #0c0e14 100%) !important;
                }
        </style>  
        """, unsafe_allow_html=True)

def style_base_layout():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300..700&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

         /* Hide Top Bar of streamlit */
            #MainMenu, footer, header {
                visibility: hidden;
                display: none !important;
            }
                
            .block-container {
                padding-top: 2rem !important;    
                padding-bottom: 2rem !important;
                max-width: 1100px !important;
            }

            h1 {
                font-family: 'Space Grotesk', sans-serif !important;
                font-size: 3.5rem !important;
                line-height: 1.2 !important;
                margin-bottom: 0rem !important;
                font-weight: 700 !important;
                background: linear-gradient(135deg, #ffffff 40%, #c084fc 100%) !important;
                -webkit-background-clip: text !important;
                -webkit-text-fill-color: transparent !important;
                letter-spacing: -1.5px !important;
            }

            h2 {
                font-family: 'Space Grotesk', sans-serif !important;
                font-size: 2.2rem !important;
                line-height: 1.2 !important;
                margin-bottom: 0rem !important;
                font-weight: 600 !important;
                background: linear-gradient(135deg, #ffffff 60%, #cbd5e1 100%) !important;
                -webkit-background-clip: text !important;
                -webkit-text-fill-color: transparent !important;
                letter-spacing: -1px !important;
            }
                
            h3, h4, p, li, label {
                font-family: 'Outfit', sans-serif !important;
            }

            button {
                border-radius: 16px !important;
                background: linear-gradient(135deg, #6366f1 0%, #a855f7 100%) !important;
                color: white !important;
                padding: 12px 28px !important;
                border: 1px solid rgba(255, 255, 255, 0.1) !important;
                box-shadow: 0 4px 20px 0 rgba(99, 102, 241, 0.3) !important;
                transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1) !important;
                font-weight: 600 !important;
                font-family: 'Outfit', sans-serif !important;
                font-size: 1rem !important;
            }

            button[kind="secondary"] {
                border-radius: 16px !important;
                background: linear-gradient(135deg, #f43f5e 0%, #ec4899 100%) !important;
                color: white !important;
                padding: 12px 28px !important;
                border: 1px solid rgba(255, 255, 255, 0.1) !important;
                box-shadow: 0 4px 20px 0 rgba(244, 63, 94, 0.3) !important;
                transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1) !important;
                font-weight: 600 !important;
                font-family: 'Outfit', sans-serif !important;
                font-size: 1rem !important;
            }

            button[kind="tertiary"] {
                border-radius: 16px !important;
                background: rgba(255, 255, 255, 0.03) !important;
                color: #e2e8f0 !important;
                padding: 12px 28px !important;
                border: 1px solid rgba(255, 255, 255, 0.08) !important;
                transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1) !important;
                font-weight: 600 !important;
                font-family: 'Outfit', sans-serif !important;
                font-size: 1rem !important;
                box-shadow: none !important;
            }

            button:hover {
                transform: scale(1.02) translateY(-2px) !important;
                box-shadow: 0 8px 25px 0 rgba(168, 85, 247, 0.45) !important;
                border-color: rgba(255, 255, 255, 0.2) !important;
            }

            button[kind="secondary"]:hover {
                transform: scale(1.02) translateY(-2px) !important;
                box-shadow: 0 8px 25px 0 rgba(244, 63, 94, 0.45) !important;
                border-color: rgba(255, 255, 255, 0.2) !important;
            }

            button[kind="tertiary"]:hover {
                transform: scale(1.02) translateY(-2px) !important;
                background: rgba(255, 255, 255, 0.07) !important;
                border-color: rgba(255, 255, 255, 0.15) !important;
                box-shadow: 0 4px 15px 0 rgba(0, 0, 0, 0.2) !important;
            }

            button:active {
                transform: scale(0.98) translateY(0px) !important;
            }

            /* Styling Streamlit Text Input fields */
            .stTextInput input {
                background: rgba(255, 255, 255, 0.03) !important;
                border: 1px solid rgba(255, 255, 255, 0.08) !important;
                border-radius: 12px !important;
                color: #f8fafc !important;
                padding: 12px 16px !important;
                font-family: 'Outfit', sans-serif !important;
                transition: all 0.25s ease !important;
            }

            .stTextInput input:focus {
                border-color: #a855f7 !important;
                background: rgba(255, 255, 255, 0.05) !important;
                box-shadow: 0 0 0 2px rgba(168, 85, 247, 0.25) !important;
            }

            /* Styling Streamlit selectbox combo */
            div[data-baseweb="select"] {
                background-color: rgba(255, 255, 255, 0.03) !important;
                border: 1px solid rgba(255, 255, 255, 0.08) !important;
                border-radius: 12px !important;
                transition: all 0.25s ease !important;
            }

            div[data-baseweb="select"]:hover {
                border-color: rgba(168, 85, 247, 0.4) !important;
            }

            /* BaseWeb Select Inner Styling */
            div[data-baseweb="select"] > div {
                background-color: transparent !important;
                color: #f8fafc !important;
            }

            /* Styling labels */
            label[data-testid="stWidgetLabel"] p {
                color: #cbd5e1 !important;
                font-weight: 500 !important;
                font-size: 0.95rem !important;
                margin-bottom: 6px !important;
            }

            /* Styling Dialog components */
            div[role="dialog"] {
                background: #0d0f17 !important;
                border: 1px solid rgba(255, 255, 255, 0.1) !important;
                border-radius: 24px !important;
                box-shadow: 0 20px 50px rgba(0, 0, 0, 0.6) !important;
            }

            /* Styling standard Streamlit dataframes */
            div[data-testid="stDataFrame"] {
                border: 1px solid rgba(255, 255, 255, 0.08) !important;
                border-radius: 16px !important;
                overflow: hidden !important;
            }

            /* Styling file uploader */
            div[data-testid="stFileUploader"] {
                background: rgba(255, 255, 255, 0.02) !important;
                border: 2px dashed rgba(255, 255, 255, 0.1) !important;
                border-radius: 16px !important;
                padding: 20px !important;
                transition: all 0.25s ease !important;
            }

            div[data-testid="stFileUploader"]:hover {
                border-color: rgba(168, 85, 247, 0.5) !important;
                background: rgba(255, 255, 255, 0.04) !important;
            }

            /* Style Camera Input container */
            div[data-testid="stCameraInput"] {
                border: 1px solid rgba(255, 255, 255, 0.08) !important;
                border-radius: 16px !important;
                overflow: hidden !important;
            }

            /* Divider colors */
            hr {
                border-color: rgba(255, 255, 255, 0.08) !important;
            }

            /* Subject card style rules */
            .subject-card-container {
                background: rgba(255, 255, 255, 0.02) !important;
                border: 1px solid rgba(255, 255, 255, 0.06) !important;
                border-left: 5px solid #a855f7 !important;
                padding: 24px !important;
                border-radius: 20px !important;
                box-shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.3) !important;
                margin-bottom: 24px !important;
                font-family: 'Outfit', sans-serif !important;
                transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1) !important;
            }

            .subject-card-container:hover {
                background: rgba(255, 255, 255, 0.04) !important;
                border-color: rgba(168, 85, 247, 0.3) !important;
                border-left-color: #c084fc !important;
                box-shadow: 0 15px 35px -5px rgba(168, 85, 247, 0.1) !important;
                transform: translateY(-4px) !important;
            }

            .subject-card-title {
                margin: 0 !important;
                color: #ffffff !important;
                font-family: 'Space Grotesk', sans-serif !important;
                font-size: 1.5rem !important;
                font-weight: 700 !important;
                letter-spacing: -0.5px !important;
            }

            .subject-card-meta {
                color: #94a3b8 !important;
                margin: 12px 0 !important;
                font-size: 0.95rem !important;
            }

            .subject-card-code {
                background: rgba(168, 85, 247, 0.12) !important;
                color: #c084fc !important;
                padding: 4px 10px !important;
                border-radius: 8px !important;
                border: 1px solid rgba(168, 85, 247, 0.2) !important;
                font-weight: 600 !important;
                font-size: 0.85rem !important;
            }

            .subject-card-section {
                color: #e2e8f0 !important;
                font-weight: 600 !important;
            }

            .subject-card-stats-wrapper {
                display: flex !important;
                gap: 12px !important;
                flex-wrap: wrap !important;
                margin-top: 18px !important;
            }

            .subject-card-stat-badge {
                background: rgba(255, 255, 255, 0.02) !important;
                padding: 6px 14px !important;
                border-radius: 12px !important;
                font-size: 0.85rem !important;
                color: #cbd5e1 !important;
                border: 1px solid rgba(255, 255, 255, 0.05) !important;
                display: flex !important;
                align-items: center !important;
                gap: 8px !important;
                transition: all 0.2s ease !important;
            }

            .subject-card-stat-badge:hover {
                background: rgba(255, 255, 255, 0.05) !important;
                border-color: rgba(255, 255, 255, 0.1) !important;
                color: #ffffff !important;
            }

            .subject-card-stat-icon {
                font-size: 1.1rem !important;
                line-height: 1 !important;
            }
        </style>  
        """, unsafe_allow_html=True)