import streamlit as st


def header_home():

    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"

    st.markdown(f"""
        <div style="
            display:flex;
            flex-direction:column;
            align-items:center;
            justify-content:center;
            margin-bottom:30px;
            margin-top:30px;">
            <img src="{logo_url}" style="height:100px;" />
            <h1 style="
                color:white;
                font-size:48px;
                font-weight:900;
                margin-top:10px;
                white-space:nowrap;
            ">
                ATTenzio
            </h1>
        </div>
    """, unsafe_allow_html=True)


def header_dashboard():

    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"

    st.markdown(f"""
        <div style="
            display:flex;
            align-items:center;
            justify-content:center;
            gap:12px;
            margin-bottom:10px;
        ">
            <img src="{logo_url}" style="height:85px;" />
            <h1 style="
                color:black;
                font-size:40px;
                font-weight:900;
                margin:0;
                white-space:nowrap;
            ">
                ATTenzio
            </h1>
        </div>
    """, unsafe_allow_html=True)