import streamlit as st
import base64
import os

def get_logo_base64():
    logo_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "assets", "logo.png"))
    try:
        with open(logo_path, "rb") as f:
            data = f.read()
            return f"data:image/png;base64,{base64.b64encode(data).decode()}"
    except Exception:
        return "https://i.ibb.co/YTYGn5qV/logo.png"

def header_home():
    logo_url = get_logo_base64()
    html = f'<div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:30px; margin-top:30px;">'
    html += f'<img src="{logo_url}" style="height:120px;" />'
    html += f'<h1 style="font-family:\'Space Grotesk\', sans-serif; font-size:52px; font-weight:800; margin-top:15px; white-space:nowrap; background:linear-gradient(135deg, #ffffff 40%, #c084fc 100%); -webkit-background-clip:text; -webkit-text-fill-color:transparent;">ATTenzio</h1>'
    html += f'</div>'
    st.markdown(html, unsafe_allow_html=True)

def header_dashboard():
    logo_url = get_logo_base64()
    html = f'<div style="display:flex; align-items:center; justify-content:center; gap:15px; margin-bottom:20px;">'
    html += f'<img src="{logo_url}" style="height:70px;" />'
    html += f'<h1 style="font-family:\'Space Grotesk\', sans-serif; font-size:40px; font-weight:800; margin:0; white-space:nowrap; background:linear-gradient(135deg, #ffffff 40%, #c084fc 100%); -webkit-background-clip:text; -webkit-text-fill-color:transparent;">ATTenzio</h1>'
    html += f'</div>'
    st.markdown(html, unsafe_allow_html=True)