
import streamlit as st

st.set_page_config(
    page_title="Python Scripts Hub",
    page_icon="🐍",
    layout="wide"
)

st.title("🐍 Python Scripts Hub")
st.write("Welcome to your local Python tools dashboard.")

section = st.sidebar.selectbox(
    "Navigate to Section",
    [
        "Dashboard",
        "Cryptography",
        "Network Tools",
        "Web Tools",
        "System Utilities",
        "Documentation"
    ]
)

if section == "Dashboard":
    st.header("Main Dashboard")
    st.write("Select a section from the sidebar.")

elif section == "Cryptography":
    st.header("Cryptography")
    st.info("Hashing and file encryption learning tools.")

elif section == "Network Tools":
    st.header("Network Tools")
    st.info("Network diagnostics for authorised lab environments.")

elif section == "Web Tools":
    st.header("Web Tools")
    st.info("Website technology and URL analysis.")

elif section == "System Utilities":
    st.header("System Utilities")
    st.info("Local system utilities.")

elif section == "Documentation":
    st.header("Documentation")
    st.info("Project instructions and usage guides.")
