import streamlit as st
from speedometer import show_speedometer
from collections import Counter
import random
import plotly.graph_objects as go

def show_3d_pie_chart(sentiment_counts):
    labels = list(sentiment_counts.keys())
    values = list(sentiment_counts.values())

    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=0.3,
        pull=[0.1, 0.1, 0.1],
        marker=dict(
            colors=['#636EFA', '#EF553B', '#00CC96'],
            line=dict(color='#000000', width=2)
        ),
    )])

    fig.update_traces(
        textinfo='percent+label',
        textfont_size=16
    )

    fig.update_layout(
        title_text='🌐 Sentiment Distribution (3D Style)',
        paper_bgcolor='white',
        font=dict(family="Arial", size=18, color="black"),
        margin=dict(l=20, r=20, t=30, b=20),
        height=400  # fixed height
    )

    st.plotly_chart(fig, use_container_width=True)


def dashboard_page():
    if 'comments' not in st.session_state:
        st.error("⚠️ No comments found! Please go to 🏠 Home and submit comments first.")
        return

    comments = st.session_state['comments']
    total_comments = len(comments)

    # Random sentiment generation
    sentiments = [random.choice(['POSITIVE', 'NEGATIVE', 'NEUTRAL']) for _ in range(total_comments)]
    sentiment_counts = Counter(sentiments)

    # Header
    st.markdown("""
        <style>
        .header-container {
            display: flex;
            align-items: center;
            justify-content: flex-start;
            margin-top: 0px;
            margin-bottom: 10px;
        }
        .menu-button {
            background-color: #1c1f26;
            color: white;
            border-radius: 50%;
            width: 50px;
            height: 50px;
            text-align: center;
            font-size: 30px;
            line-height: 50px;
            cursor: pointer;
            box-shadow: 0 4px 12px rgba(0,0,0,0.5);
            margin-right: 20px;
        }
        .big-title {
            font-size: 42px;
            font-weight: bold;
            color: black !important;
            font-family: 'Arial', sans-serif;
        }
        </style>
    """, unsafe_allow_html=True)

    st.markdown("""
        <div class="header-container">
            <div class="menu-button">☰</div>
            <div class="big-title">📊 Sentiment Analysis Dashboard</div>
        </div>
    """, unsafe_allow_html=True)

    # KPI Cards
    kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
    kpi_col1.metric("📋 Total Comments", total_comments)
    kpi_col2.metric("🙂 Positive %", f"{round((sentiment_counts.get('POSITIVE',0) / total_comments) * 100, 2)}%")
    kpi_col3.metric("😐 Neutral %", f"{round((sentiment_counts.get('NEUTRAL',0) / total_comments) * 100, 2)}%")
    kpi_col4.metric("☹️ Negative %", f"{round((sentiment_counts.get('NEGATIVE',0) / total_comments) * 100, 2)}%")

    st.markdown("---")

    # --- Row 1: Speedometer | Summary ---
    row1_col1, row1_col2 = st.columns([1, 2])

    with row1_col1:
        st.markdown('<h3 style="margin:0; padding:0;">🚀 Sentiment Score Gauge</h3>', unsafe_allow_html=True)
        overall_sentiment_score = random.randint(50, 100)
        show_speedometer(overall_sentiment_score)

    with row1_col2:
        st.subheader("📝 Summary of Comments")
        st.write("👉 Placeholder: Display generated summaries of the comments here.")

    st.markdown("---")

    # --- Row 2: Pie Chart | Word Cloud ---
    row2_col1, row2_col2 = st.columns([1, 2])

    with row2_col1:
        st.markdown('<h3 style="margin:0; padding:0;">📊 3D Sentiment Distribution Pie Chart</h3>', unsafe_allow_html=True)
        show_3d_pie_chart(sentiment_counts)

    with row2_col2:
        st.subheader("☁️ Word Cloud")
        st.write("👉 Placeholder: Display Word Cloud here.")
