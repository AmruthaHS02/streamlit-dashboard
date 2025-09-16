import streamlit as st
from home import home_page
from dashboard import dashboard_page

st.set_page_config(page_title="Sentiment Analysis App", layout="wide")

# Initialize session state
if 'page_select' not in st.session_state:
    st.session_state['page_select'] = "🏠 Home"
if 'go_to_dashboard' not in st.session_state:
    st.session_state['go_to_dashboard'] = False

# Auto-switch to Dashboard when requested
if st.session_state['go_to_dashboard']:
    st.session_state['page_select'] = "📊 Dashboard"
    st.session_state['go_to_dashboard'] = False

# Render appropriate page
if st.session_state['page_select'] == "🏠 Home":
    home_page()
elif st.session_state['page_select'] == "📊 Dashboard":
    dashboard_page()
