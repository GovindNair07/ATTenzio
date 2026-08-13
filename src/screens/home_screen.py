import streamlit as st
from src.components.header import header_home
from src.components.footer import footer_home
from src.ui.base_layout import style_base_layout, style_background_home

def home_screen():
    header_home()
    style_background_home()
    style_base_layout()

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown("<h2 style='color:#f8fafc; font-family:\"Space Grotesk\", sans-serif; font-size:2rem; font-weight:700; margin-bottom:1rem;'>I'm Student</h2>", unsafe_allow_html=True)
        st.image("https://i.ibb.co/844D9Lrt/mascot-student.png", width=120)
        st.space()
        if st.button('Student Portal', type='primary', icon=':material/arrow_outward:', icon_position='right', use_container_width=True):
            st.session_state['login_type']='student'
            st.rerun()

    with col2:
        st.markdown("<h2 style='color:#f8fafc; font-family:\"Space Grotesk\", sans-serif; font-size:2rem; font-weight:700; margin-bottom:1rem;'>I'm Teacher</h2>", unsafe_allow_html=True)
        st.image("https://i.ibb.co/CsmQQV6X/mascot-prof.png", width=145)
        st.space()
        if st.button('Teacher Portal', type='primary', icon=':material/arrow_outward:', icon_position='right', use_container_width=True):
            st.session_state['login_type']='teacher'
            st.rerun()

    footer_home()