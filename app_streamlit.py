import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(layout="wide", page_title="Social Media Engagement Dashboard")

st.title("Social Media Engagement Dashboard")

st.markdown("This dashboard displays interactive visualizations for the social media engagement dataset.")

uploaded = st.sidebar.file_uploader('Upload CSV file (optional)', type=['csv'])
default_path = r"D:\DATA SCIENCE\synthetic_social_media_engagement.csv"

if uploaded is not None:
    try:
        df = pd.read_csv(uploaded)
    except Exception as e:
        st.error(f'Error reading uploaded file: {e}')
        st.stop()
else:
    try:
        df = pd.read_csv(default_path)
    except Exception as e:
        st.error(f'Could not read default file at {default_path}. Upload a CSV or fix the path.\nError: {e}')
        st.stop()

# Basic preprocessing
if 'account_creation_date' in df.columns:
    df['account_creation_date'] = pd.to_datetime(df['account_creation_date'], errors='coerce')
if 'post_date' in df.columns:
    df['post_date'] = pd.to_datetime(df['post_date'], errors='coerce')

numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()

st.sidebar.header('Filters')
topic_options = ['All'] + sorted(df['topic'].dropna().unique().tolist()) if 'topic' in df.columns else ['All']
topic = st.sidebar.selectbox('Topic', topic_options)
gender_options = ['All'] + sorted(df['user_gender'].dropna().unique().tolist()) if 'user_gender' in df.columns else ['All']
gender = st.sidebar.selectbox('User Gender', gender_options)
verified_options = ['All'] + sorted(df['is_verified'].dropna().unique().astype(str).tolist()) if 'is_verified' in df.columns else ['All']
verified = st.sidebar.selectbox('Is Verified', verified_options)

min_followers = int(df['followers_count'].min()) if 'followers_count' in df.columns else 0
max_followers = int(df['followers_count'].max()) if 'followers_count' in df.columns else 1000
f_min, f_max = st.sidebar.slider('Followers range', min_followers, max_followers, (min_followers, max_followers))

# apply filters
df_filtered = df.copy()
if topic != 'All' and 'topic' in df.columns:
    df_filtered = df_filtered[df_filtered['topic'] == topic]
if gender != 'All' and 'user_gender' in df.columns:
    df_filtered = df_filtered[df_filtered['user_gender'] == gender]
if verified != 'All' and 'is_verified' in df.columns:
    df_filtered = df_filtered[df_filtered['is_verified'].astype(str) == verified]
if 'followers_count' in df_filtered.columns:
    df_filtered = df_filtered[(df_filtered['followers_count'] >= f_min) & (df_filtered['followers_count'] <= f_max)]

st.subheader('Dataset overview')
col1, col2 = st.columns([1, 3])
with col1:
    st.write('Rows, Columns')
    st.metric('Shape', f"{df_filtered.shape[0]} rows x {df_filtered.shape[1]} cols")
    if 'engagement_rate' in df_filtered.columns:
        st.metric('Avg Engagement', f"{df_filtered['engagement_rate'].mean():.4f}")
with col2:
    st.write('Preview')
    st.dataframe(df_filtered.head(20))

st.markdown('---')

# KPIs
st.subheader('Key Metrics')
k1, k2, k3, k4 = st.columns(4)
if 'engagement_rate' in df_filtered.columns:
    k1.metric('Avg Engagement Rate', f"{df_filtered['engagement_rate'].mean():.4f}")
else:
    k1.metric('Avg Engagement Rate', 'N/A')
if 'likes' in df_filtered.columns:
    k2.metric('Avg Likes', f"{df_filtered['likes'].mean():.1f}")
else:
    k2.metric('Avg Likes', 'N/A')
if 'comments' in df_filtered.columns:
    k3.metric('Avg Comments', f"{df_filtered['comments'].mean():.1f}")
else:
    k3.metric('Avg Comments', 'N/A')
if 'shares' in df_filtered.columns:
    k4.metric('Avg Shares', f"{df_filtered['shares'].mean():.1f}")
else:
    k4.metric('Avg Shares', 'N/A')

st.markdown('---')

# Visualizations
st.subheader('Visualizations')

# Engagement by topic
if 'topic' in df_filtered.columns and 'engagement_rate' in df_filtered.columns:
    fig_topic = px.bar(df_filtered.groupby('topic', dropna=False)['engagement_rate'].mean().reset_index().sort_values('engagement_rate', ascending=False),
                       x='topic', y='engagement_rate', title='Average Engagement Rate by Topic')
    st.plotly_chart(fig_topic, use_container_width=True)

cols = st.columns(2)
with cols[0]:
    # Correlation heatmap
    if len(numeric_cols) >= 2:
        corr = df_filtered[numeric_cols].corr()
        fig_corr = px.imshow(corr, text_auto='.2f', title='Correlation Matrix (numeric columns)')
        st.plotly_chart(fig_corr, use_container_width=True)
with cols[1]:
    # Gender engagement
    if 'user_gender' in df_filtered.columns and 'engagement_rate' in df_filtered.columns:
        gender_df = df_filtered.groupby('user_gender')['engagement_rate'].mean().reset_index()
        fig_gender = px.bar(gender_df, x='user_gender', y='engagement_rate', title='Avg Engagement by Gender')
        st.plotly_chart(fig_gender, use_container_width=True)

st.markdown('---')

# Scatter: followers vs engagement
if 'followers_count' in df_filtered.columns and 'engagement_rate' in df_filtered.columns:
    st.subheader('Followers vs Engagement')
    fig_scatter = px.scatter(df_filtered, x='followers_count', y='engagement_rate', color='topic' if 'topic' in df_filtered.columns else None,
                             size='followers_count' if 'followers_count' in df_filtered.columns else None,
                             hover_data=df_filtered.columns.tolist(),
                             title='Followers Count vs Engagement Rate (log scale x)')
    fig_scatter.update_xaxes(type='log')
    st.plotly_chart(fig_scatter, use_container_width=True)

st.markdown('---')

# Distribution selector
st.subheader('Distribution Explorer')
dist_col = st.selectbox('Select numeric column', ['None'] + numeric_cols)
if dist_col and dist_col != 'None':
    fig_hist = px.histogram(df_filtered, x=dist_col, nbins=50, title=f'Distribution of {dist_col}')
    st.plotly_chart(fig_hist, use_container_width=True)

st.markdown('---')
st.write('Dashboard created from `synthetic_social_media_engagement.csv`. Use the sidebar to upload another CSV or adjust filters.')
