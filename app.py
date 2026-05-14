import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import time
from datetime import datetime, timedelta

st.set_page_config(page_title="Аналитика", layout="wide")

@st.cache_data
def load_fake_data():
    np.random.seed(42)
    dates = [datetime.now() - timedelta(days=i) for i in range(30)]
    dates.reverse()
    
    data = {
        "Дата": dates,
        "DAU (Активные пользователи)": np.random.randint(500, 1500, size=30),
        "Новые отзывы": np.random.randint(10, 100, size=30),
        "Конверсия в покупку (%)": np.random.uniform(1.5, 5.5, size=30)
    }
    return pd.DataFrame(data)

st.sidebar.header("Настройки данных")
uploaded_file = st.sidebar.file_uploader("Загрузить свои данные (CSV)", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.sidebar.success("Файл загружен!")
    
    st.sidebar.markdown("**Назначьте колонки для графиков:**")
    date_col = st.sidebar.selectbox("Колонка с датой", df.columns)
    dau_col = st.sidebar.selectbox("Колонка с DAU", df.columns)
    reviews_col = st.sidebar.selectbox("Колонка с отзывами", df.columns)
    conv_col = st.sidebar.selectbox("Колонка с конверсией", df.columns)
else:
    df = load_fake_data()
    st.sidebar.info("Используются демо-данные. Чтобы работать с реальной таблицей, загрузите свой файл в формате .csv")
    
    date_col = "Дата"
    dau_col = "DAU (Активные пользователи)"
    reviews_col = "Новые отзывы"
    conv_col = "Конверсия в покупку (%)"

st.title("Дашборд аналитики")
st.markdown("MVP панели управления метриками. Поддерживает загрузку пользовательских данных (CSV)")
st.divider()

st.subheader("Ключевые показатели")
col1, col2, col3 = st.columns(3)

try:
    total_users = df[dau_col].sum()
    avg_conversion = df[conv_col].mean()
    total_reviews = df[reviews_col].sum()

    col1.metric(label=f"Суммарный трафик ({dau_col})", value=f"{total_users:,.0f}")
    col2.metric(label=f"Средняя {conv_col}", value=f"{avg_conversion:.1f}%")
    col3.metric(label=f"Всего {reviews_col}", value=f"{total_reviews:,.0f}")
except Exception as e:
    st.error("Ошибка вычисления метрик. Убедитесь, что выбраны числовые колонки")

st.divider()

col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Динамика активности")
    try:
        fig_dau = px.line(df, x=date_col, y=dau_col, markers=True, line_shape="spline")
        fig_dau.update_traces(line_color="#cb11ab")
        st.plotly_chart(fig_dau, use_container_width=True)
    except:
        st.warning("Не удалось построить график. Проверьте данные")

with col_right:
    st.subheader("Влияние отзывов на конверсию")
    with st.spinner("Загрузка графика с линией тренда..."):
        try:
            fig_scatter = px.scatter(df, x=reviews_col, y=conv_col, trendline="ols")
            fig_scatter.update_traces(marker_color="#cb11ab", marker_size=10)
            st.plotly_chart(fig_scatter, use_container_width=True)
        except:
            st.warning("Не удалось построить график. Проверьте данные")

with st.expander("Посмотреть сырые данные (Таблица)"):
    st.dataframe(df, use_container_width=True)