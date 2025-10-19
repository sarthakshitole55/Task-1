import streamlit as st
import altair as alt
import pandas as pd
from data_fetch import fetch_stock_data
from indicators import calculate_indicators
from pattern_detection import detect_ma_crossover, detect_rsi_dips
from backtest import backtest_ma_crossover

st.title("Stock Pattern Recognition Dashboard")

ticker = st.text_input("Enter Stock Ticker", "AAPL")
start_date = st.date_input("Start Date", pd.to_datetime('2023-01-01'))
end_date = st.date_input("End Date", pd.to_datetime('2025-01-01'))

if st.button("Fetch and Analyze"):
    data = fetch_stock_data(ticker, start_date, end_date)
    data = calculate_indicators(data)
    data = detect_ma_crossover(data)
    data = detect_rsi_dips(data)

    base = alt.Chart(data.reset_index()).encode(x='Date:T')
    price_line = base.mark_line(color='blue').encode(y='Close:Q')
    ma50_line = base.mark_line(color='orange').encode(y='MA50:Q')
    ma200_line = base.mark_line(color='green').encode(y='MA200:Q')
    crossover_points = alt.Chart(data.reset_index().query('Signal == 1')).mark_point(color='green', size=100, shape='triangle-up').encode(x='Date:T', y='Close:Q')
    chart = price_line + ma50_line + ma200_line + crossover_points
    st.altair_chart(chart, use_container_width=True)

    st.write("Backtest Results:")
    mean_return, std_return = backtest_ma_crossover(data)
    st.write(f"Average return after Golden Cross: {mean_return*-100:.2f}% ± {std_return*100:.2f}%")
