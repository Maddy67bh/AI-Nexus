import streamlit as st

def load_css():
    st.markdown("""
    <style>
    .main {
        background-color: #0F172A;
    }

    .title {
        font-size: 42px;
        font-weight: bold;
        color: #4F46E5;
    }

    .subtitle {
        font-size: 18px;
        color: #94A3B8;
    }
    </style>
    """, unsafe_allow_html=True)