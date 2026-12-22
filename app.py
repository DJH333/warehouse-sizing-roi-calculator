import streamlit as st
from sizing.goods_to_person import required_peak_totes


orders_per_day = st.number_input("orders per day", min_value=0, value=8000, step=20)
st.write("orders per day is", orders_per_day)

lines_per_order = st.number_input("lines per order", min_value=0.0, value=2.5, step=0.25)
st.write("lines per order is", lines_per_order)

hours_per_shift = st.number_input("hours per shift", min_value=0.25, value=8.0, step=0.25)
st.write("hours per shift is", hours_per_shift)

shifts_per_day = st.number_input("shifts per day", min_value=1, value=2, step=1)
st.write("shifts per day is", shifts_per_day)

peak_multiplier = st.number_input("peak multiplier", min_value=1.0, value=1.6, step=0.05)
st.write("peak multiplier is", peak_multiplier)



peak_totes_per_hour = required_peak_totes(orders_per_day, lines_per_order, hours_per_shift,
                                          shifts_per_day, peak_multiplier)
st.write("peak totes per hour is", peak_totes_per_hour)
