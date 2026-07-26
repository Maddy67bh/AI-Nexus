import streamlit as st
from modules.chatbot import chatbot


# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="AI Nexus",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------
# Sidebar
# -------------------------------
with st.sidebar:
    st.title("🤖 AI Nexus")
    st.markdown("---")

    menu = st.radio(
        "Navigation",
        [
            "🏠 Home",
            "🤖 AI Chat",
            "📄 PDF Chat",
            "📑 Resume Analyzer",
            "💻 Code Assistant",
            "🌍 Translator",
            "📊 CSV Analyzer",
            "🖼️ Image AI",
            "🎤 Voice AI",
            "✍️ AI Writer"
        ]
    )

# -------------------------------
# Home Page
# -------------------------------
if menu == "🏠 Home":
    st.title("🚀 AI Nexus")
    st.subheader("Enterprise Multi AI Assistant")

    st.write("""
Welcome to **AI Nexus**.

This is a professional AI platform that combines multiple AI tools into one application.
""")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Modules", "9")

    with col2:
        st.metric("Version", "1.0")

    with col3:
        st.metric("Status", "Development")


elif menu == "🤖 AI Chat":
    chatbot()

else:
    st.title(menu)
    st.info("🚧 This module will be implemented soon.")
