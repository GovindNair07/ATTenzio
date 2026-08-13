import streamlit as st

def footer_home():
    st.markdown(f"""
        <div style="margin-top:3rem; display:flex; gap:6px; justify-content:center; align-items:center;">
            <p style="font-weight:600; color:#94a3b8; font-family:'Outfit', sans-serif; font-size: 0.95rem; letter-spacing: 0.5px;">
                🤖 AI Attendance • 👤 Face ID Verification • 🎙️ Voice Sign-in
            </p>  
        </div>
        """, unsafe_allow_html=True)

def footer_dashboard():
    st.markdown(f"""
        <div style="margin-top:3rem; display:flex; gap:6px; justify-content:center; align-items:center;">
            <p style="font-weight:600; color:#64748b; font-family:'Outfit', sans-serif; font-size: 0.95rem; letter-spacing: 0.5px;">
                🤖 AI Attendance • 👤 Face ID Verification • 🎙️ Voice Sign-in
            </p>  
        </div>
        """, unsafe_allow_html=True)
