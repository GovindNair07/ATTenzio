import streamlit as st

def subject_card(name, code, section, stats=None, footer_callback=None):
    html = '<div class="subject-card-container">'
    html += f'<h3 class="subject-card-title">{name}</h3>'
    html += f'<p class="subject-card-meta">Code: <span class="subject-card-code">{code}</span> &nbsp;|&nbsp; Section: <span class="subject-card-section">{section}</span></p>'
    
    if stats:
        html += '<div class="subject-card-stats-wrapper">'
        for icon, label, value in stats:
            html += f'<div class="subject-card-stat-badge"><span class="subject-card-stat-icon">{icon}</span><span>{label}: <b>{value}</b></span></div>'
        html += '</div>'

    html += '</div>'

    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()
