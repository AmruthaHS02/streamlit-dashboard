import streamlit as st
import pandas as pd

def home_page():
    # Hide Streamlit default menu and footer
    st.markdown("""
        <style>
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        </style>
    """, unsafe_allow_html=True)

    st.markdown("""
        <style>
        .big-title {
            font-size: 48px;
            font-weight: bold;
            color: black !important;
            font-family: 'Arial', sans-serif;
            text-align: left;
            margin-top: 10px;
            margin-bottom: 20px;
        }
        </style>
        <div class="big-title">📊 Sentiment Analysis</div>
    """, unsafe_allow_html=True)

    with st.form(key="input_form"):
        st.header("Provide Comments")

        uploaded_file = st.file_uploader("Upload CSV (with 'comment' column)", type=['csv'])
        manual_text = st.text_area("Or type multiple comments manually (one per line):")
        single_comment = st.text_input("Or type a single comment:")

        submit_button = st.form_submit_button(label="Run Analysis")

    if submit_button:
        comments = []

        if uploaded_file:
            df = pd.read_csv(uploaded_file)
            if 'comment' in df.columns:
                comments = df['comment'].tolist()
            else:
                st.error("❌ CSV must contain a 'comment' column!")
                return

        if manual_text:
            comments += [line.strip() for line in manual_text.split("\n") if line.strip()]

        if single_comment.strip():
            comments.append(single_comment.strip())

        if comments:
            st.session_state['comments'] = comments
            st.session_state['go_to_dashboard'] = True
        else:
            st.warning("⚠️ Please provide comments.")
