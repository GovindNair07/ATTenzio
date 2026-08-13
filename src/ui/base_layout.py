import streamlit as st

def style_background_home():
    st.markdown("""
        <style>
                .stApp {
                    background: linear-gradient(135deg, #090d16 0%, #1a103c 50%, #2b0b3d 100%) !important;
                }

                .stApp div[data-testid="stColumn"] {
                    background: rgba(255, 255, 255, 0.03) !important;
                    border: 1px solid rgba(255, 255, 255, 0.08) !important;
                    backdrop-filter: blur(16px) !important;
                    -webkit-backdrop-filter: blur(16px) !important;
                    padding: 2.5rem !important;
                    border-radius: 2rem !important;
                    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37) !important;
                    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
                }

                .stApp div[data-testid="stColumn"]:hover {
                    border-color: rgba(139, 92, 246, 0.4) !important;
                    box-shadow: 0 8px 32px 0 rgba(139, 92, 246, 0.2) !important;
                    transform: translateY(-4px) !important;
                }
        </style>  
        """, unsafe_allow_html=True)

def style_background_dashboard():
    st.markdown("""
        <style>
                .stApp {
                    background: linear-gradient(135deg, #070a13 0%, #0f172a 100%) !important;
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
            }
                
            .block-container {
                padding-top: 1.5rem !important;    
            }

            h1 {
                font-family: 'Space Grotesk', sans-serif !important;
                font-size: 3.5rem !important;
                line-height: 1.2 !important;
                margin-bottom: 0rem !important;
                font-weight: 700 !important;
                background: linear-gradient(135deg, #ffffff 30%, #c084fc 100%) !important;
                -webkit-background-clip: text !important;
                -webkit-text-fill-color: transparent !important;
            }

            h2 {
                font-family: 'Space Grotesk', sans-serif !important;
                font-size: 2rem !important;
                line-height: 1.2 !important;
                margin-bottom: 0rem !important;
                font-weight: 600 !important;
            }
                
            h3, h4, p {
                font-family: 'Outfit', sans-serif !important;
            }

            button {
                border-radius: 1.5rem !important;
                background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%) !important;
                color: white !important;
                padding: 10px 24px !important;
                border: none !important;
                box-shadow: 0 4px 14px 0 rgba(99, 102, 241, 0.4) !important;
                transition: all 0.25s ease-in-out !important;
                font-weight: 600 !important;
                font-family: 'Outfit', sans-serif !important;
            }

            button[kind="secondary"] {
                border-radius: 1.5rem !important;
                background: linear-gradient(135deg, #ec4899 0%, #d946ef 100%) !important;
                color: white !important;
                padding: 10px 24px !important;
                border: none !important;
                box-shadow: 0 4px 14px 0 rgba(236, 72, 153, 0.4) !important;
                transition: all 0.25s ease-in-out !important;
                font-weight: 600 !important;
                font-family: 'Outfit', sans-serif !important;
            }

            button[kind="tertiary"] {
                border-radius: 1.5rem !important;
                background: rgba(255, 255, 255, 0.05) !important;
                color: #e2e8f0 !important;
                padding: 10px 24px !important;
                border: 1px solid rgba(255, 255, 255, 0.1) !important;
                transition: all 0.25s ease-in-out !important;
                font-weight: 600 !important;
                font-family: 'Outfit', sans-serif !important;
            }

            button:hover {
                transform: scale(1.04) !important;
                box-shadow: 0 6px 20px 0 rgba(139, 92, 246, 0.5) !important;
            }

            button[kind="secondary"]:hover {
                transform: scale(1.04) !important;
                box-shadow: 0 6px 20px 0 rgba(236, 72, 153, 0.5) !important;
            }

            button[kind="tertiary"]:hover {
                transform: scale(1.04) !important;
                background: rgba(255, 255, 255, 0.1) !important;
                border-color: rgba(255, 255, 255, 0.2) !important;
                box-shadow: none !important;
            }
        </style>  
        """, unsafe_allow_html=True)