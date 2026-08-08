"""
Purpose: Main entry point for the PhonePe Streamlit Analytics Application.
Handles page configuration, routing (if using st.navigation or traditional pages), and global state.
"""
import streamlit as st

# Configure the main page
st.set_page_config(
    page_title="PhonePe Analytics Portal",
    page_icon="💸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for PhonePe branding (Purple/Green)
st.markdown("""
<style>
    .stApp {
        background-color: #F8F9FA;
    }
    .css-1d391kg {
        background-color: #5E21AC; /* PhonePe Purple */
        color: white;
    }
    .css-1v3fvcr {
        color: white;
    }
    h1, h2, h3 {
        color: #5E21AC;
    }
    /* Simple branding in the sidebar */
    [data-testid="stSidebarNav"]::before {
        content: "PhonePe Internal Analytics";
        font-weight: bold;
        font-size: 20px;
        color: white;
        display: block;
        padding: 20px;
    }
    /* Hide the default 'App' page from the sidebar list */
    [data-testid="stSidebarNav"] ul li:first-child {
        display: none;
    }
</style>
""", unsafe_allow_html=True)

# The Streamlit multi-page app natively uses the `pages/` directory.
# Since we have a '01_Home.py' page, we don't need 'App' to show anything.
# We will automatically route the user to the Home page.
try:
    st.switch_page("pages/01_Home.py")
except Exception:
    st.title("💸 PhonePe Business Intelligence Portal")
    st.info("Please select 'Home' from the sidebar to begin.")
