import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime, timedelta

st.set_page_config(page_title="Аналитика", layout="wide")

@st.cache_data
def load_data():
    np.random.seed(42)
    dates = [datetime.now() - timedelta(days=i) for i in range(30)]
    dates.reverse()
    
    data = {
        "Дата": dates,
        "DAU (Активные пользователи)": np.random.randint(500, 1500, size=30),
        "Новые отзывы": np.random.randint(10, 100, size=30),
        "Конверсия в покупку (%)": np.random.uniform(1.5, 5.5, size=30)
    }
    df = pd.DataFrame(data)
    return df

df = load_data()

st.title("Дашборд аналитики")
st.markdown("MVP панели управления метриками")
st.divider()

st.subheader("Ключевые показатели за 30 дней")
col1, col2, col3 = st.columns(3)

total_users = df["DAU (Активные пользователи)"].sum()
avg_conversion = df["Конверсия в покупку (%)"].mean()
total_reviews = df["Новые отзывы"].sum()

col1.metric(label="Общий трафик (MAU)", value=f"{total_users:,}", delta="12%")
col2.metric(label="Средняя конверсия", value=f"{avg_conversion:.1f}%", delta="-0.5%")
col3.metric(label="Собрано отзывов", value=f"{total_reviews}", delta="24%")

st.divider()

col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Динамика активности (DAU)")
    fig_dau = px.line(df, x="Дата", y="DAU (Активные пользователи)", markers=True, line_shape="spline")
    fig_dau.update_traces(line_color="#cb11ab")
    st.plotly_chart(fig_dau, use_container_width=True)

with col_right:
    st.subheader("Отзывы vs конверсия")
    fig_scatter = px.scatter(df, x="Новые отзывы", y="Конверсия в покупку (%)", trendline="ols")
    fig_scatter.update_traces(marker_color="#cb11ab")
    st.plotly_chart(fig_scatter, use_container_width=True)

with st.expander("Посмотреть сырые данные (Таблица)"):
    st.dataframe(df, use_container_width=True)