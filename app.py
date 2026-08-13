
import socket
# Save original getaddrinfo
original_getaddrinfo = socket.getaddrinfo
def patched_getaddrinfo(host, port, *args, **kwargs):
    if host == "mvofzdtznfkbjktjnbnm.supabase.co":
        # Force resolution to Cloudflare IP addresses to bypass local DNS caching issues
        return original_getaddrinfo("172.64.149.246", port, *args, **kwargs)
    return original_getaddrinfo(host, port, *args, **kwargs)
socket.getaddrinfo = patched_getaddrinfo

import streamlit as st
import os
from PIL import Image

from src.screens.home_screen import home_screen
from src.screens.teacher_screen import teacher_screen
from src.screens.student_screen import student_screen

from src.components.dialog_auto_enroll import auto_enroll_dialog

def main():
    logo_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "src", "assets", "logo.png"))
    try:
        logo_img = Image.open(logo_path)
    except Exception:
        logo_img = "https://i.ibb.co/YTYGn5qV/logo.png"

    st.set_page_config(
        page_title='ATTenzio - Making Attendance faster using AI',
        page_icon=logo_img
    )
    if 'login_type' not in st.session_state:
        st.session_state['login_type'] = None

    match st.session_state['login_type']:
        case 'teacher':
            teacher_screen()

        case 'student':
            student_screen()
        
        case None:
            home_screen()


    join_code = st.query_params.get('join-code')
    if join_code:
        if st.session_state.login_type != 'student':
            st.session_state.login_type = 'student'
            st.rerun()
        if st.session_state.get('is_logged_in') and st.session_state.get('user_role') == 'student':
            auto_enroll_dialog(join_code)
main()