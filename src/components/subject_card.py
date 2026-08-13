import streamlit as st

def subject_card(name, code, section, stats=None, footer_callback=None):
    html = f'<div style="background: rgba(255, 255, 255, 0.03); border-left: 6px solid #8b5cf6; padding: 24px; border-radius: 16px; border-top: 1px solid rgba(255, 255, 255, 0.08); border-right: 1px solid rgba(255, 255, 255, 0.08); border-bottom: 1px solid rgba(255, 255, 255, 0.08); box-shadow: 0 4px 20px 0 rgba(0, 0, 0, 0.25); margin-bottom: 20px; font-family: \'Outfit\', sans-serif;">'
    html += f'<h3 style="margin: 0; color: #ffffff; font-family: \'Space Grotesk\', sans-serif; font-size: 1.5rem; font-weight: 700; letter-spacing: -0.5px;">{name}</h3>'
    html += f'<p style="color: #94a3b8; margin: 12px 0; font-size: 0.95rem;">Code: <span style="background: rgba(139, 92, 246, 0.15); color: #c084fc; padding: 3px 10px; border-radius: 6px; border: 1px solid rgba(139, 92, 246, 0.25); font-weight: 600;">{code}</span> &nbsp;|&nbsp; Section: <span style="color: #e2e8f0; font-weight: 600;">{section}</span></p>'
    
    if stats:
        html += '<div style="display: flex; gap: 10px; flex-wrap: wrap; margin-top: 15px;">'
        for icon, label, value in stats:
            html += f'<div style="background: rgba(255, 255, 255, 0.04); padding: 6px 14px; border-radius: 10px; font-size: 0.88rem; color: #cbd5e1; border: 1px solid rgba(255, 255, 255, 0.06); display: flex; align-items: center; gap: 6px;"><span style="font-size: 1.1rem; line-height: 1;">{icon}</span><span>{label}: <b>{value}</b></span></div>'
        html += '</div>'

    html += '</div>'

    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()
