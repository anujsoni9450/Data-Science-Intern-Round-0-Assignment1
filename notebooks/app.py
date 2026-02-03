import streamlit as st
import pandas as pd
import plotly.express as px

import os

@st.cache_data
def load_data():
    # This finds the folder where app.py is located
    base_path = os.path.dirname(__file__)
    
    # This joins that folder path with your filename
    # If the CSV is in the SAME folder as app.py:
    file_path = os.path.join(base_path, 'merged_data.csv')
    
    # OR if the CSV is in the ROOT folder (one level up from app.py):
    # file_path = os.path.join(base_path, '..', 'merged_data.csv')
    
    df = pd.read_csv(file_path)
    return df

df = load_data()

# 2. Title and Sidebar
st.title("📊 Primetrade.ai: Trader Behavior Dashboard")
st.sidebar.header("Filter Settings")
sentiment_filter = st.sidebar.multiselect(
    "Select Market Sentiment:",
    options=df['Sentiment_Group'].unique(),
    default=df['Sentiment_Group'].unique()
)

filtered_df = df[df['Sentiment_Group'].isin(sentiment_filter)]

# 3. Key Metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Trades", f"{len(filtered_df):,}")
col2.metric("Avg Win Rate", f"{filtered_df['is_win'].mean():.2%}")
col3.metric("Avg Trade Size", f"${filtered_df['Size USD'].mean():.2f}")

# 4. Interactive Chart: PnL Distribution
st.subheader("PnL Distribution by Sentiment")
fig = px.box(filtered_df, x='Sentiment_Group', y='Closed PnL', color='Sentiment_Group', 
             title="Profit & Loss Variation")
st.plotly_chart(fig)

# 5. Interactive Chart: Size vs Sentiment
st.subheader("Trading Behavior: Position Size")
fig2 = px.histogram(filtered_df, x='Size USD', color='Sentiment_Group', barmode='overlay',
                   title="Risk Exposure (Trade Size) Distribution")
st.plotly_chart(fig2)

st.write("Created by Anuj Soni - IIIT Bhagalpur")