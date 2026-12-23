import streamlit as st
from sizing.goods_to_person import (required_peak_totes, required_peak_units,
                                    workstations_required, robot_fleet_size)
from sizing.finance import (upfront_cost, annual_savings, payback_period, roi)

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

units_per_line = st.number_input("units per line", min_value=1.0, value=1.5, step=0.25)
st.write("units per line is", units_per_line)

picks_per_workstation = st.number_input("picks per workstation", min_value=1, value=350, step=1)
st.write("picks per workstation is", picks_per_workstation)

totes_per_trip = st.number_input("totes per trip", min_value=1, value=4, step=1)
st.write("totes per trip is", totes_per_trip)

full_cycle_time = st.number_input("full cycle (seconds per trip)", min_value=1, value=300, step=1)
st.write("full cycle time is", full_cycle_time)

utilization_factor = st.number_input("utilization factor(0-1)", min_value=0.01, max_value=1.0, value=0.8,
                                     step=0.01)
st.write("robot utilization factor is", utilization_factor)

peak_totes_per_hour = required_peak_totes(
    orders_per_day=orders_per_day,
    lines_per_order=lines_per_order,
    hours_per_shift=hours_per_shift,
    shifts_per_day=shifts_per_day,
    peak_multiplier=peak_multiplier
)
st.write("peak totes per hour is", peak_totes_per_hour)

peak_units_per_hour = required_peak_units(
    orders_per_day=orders_per_day,
    lines_per_order=lines_per_order,
    units_per_line=units_per_line,
    hours_per_shift=hours_per_shift,
    shifts_per_day=shifts_per_day,
    peak_multiplier=peak_multiplier
)
st.write("peak units per hour is", peak_units_per_hour)

workstations = workstations_required(
    peak_units_per_hour=peak_units_per_hour,
    picks_per_workstation=picks_per_workstation
)
st.write("workstations required is", workstations)

number_of_robots = robot_fleet_size(
    peak_totes_per_hour=peak_totes_per_hour,
    totes_per_trip=totes_per_trip,
    full_cycle_time=full_cycle_time,
    utilization_factor=utilization_factor
)
st.write("number of robots required is", number_of_robots)

robot_unit_cost = st.number_input("robot unit cost", min_value=0, value=40000, step=100)
st.write("robot unit cost is", robot_unit_cost, "$")

workstation_cost = st.number_input("workstation unit cost", min_value=0, value=60000, step=100)
st.write("workstation unit cost is", workstation_cost, "$")

integration_cost = st.number_input("integration cost", min_value=0, value=500000, step=1000)
st.write("integration cost is", integration_cost, "$")

current_manual_pickers = st.number_input("current manual pickers", min_value=1, value=25, step=1)
st.write("current manual pickers is", current_manual_pickers)

operators_per_workstation = st.number_input("operator per workstation", min_value=1, value=1, step=1)
st.write("operator per workstation is", operators_per_workstation)

operating_days_per_year = st.number_input("operating days per year", min_value=1, max_value=365, value=300, step=1)
st.write("operating days per year is", operating_days_per_year)

fully_loaded_hourly_wage = st.number_input("fully loaded hourly wage", min_value=0.0, value=28.0, step=0.10)
st.write("fully loaded hourly wage is", fully_loaded_hourly_wage, "$/hr")

roi_years = st.number_input("roi years", min_value=0.25, value=3.0, step=0.25)
st.write("roi years is", roi_years)

initial_cost = upfront_cost(
    number_of_robots=number_of_robots,
    robot_unit_cost=robot_unit_cost,
    workstations_needed=workstations,
    workstation_cost=workstation_cost,
    integration_cost=integration_cost,
)
st.write("upfront cost is", initial_cost, "$")

savings_per_year = annual_savings(
    current_manual_pickers=current_manual_pickers,
    hours_per_shift=hours_per_shift,
    shifts_per_day=shifts_per_day,
    fully_loaded_hourly_wage=fully_loaded_hourly_wage,
    workstations_needed=workstations,
    operators_per_workstation=operators_per_workstation,
    operating_days_per_year=operating_days_per_year,
)
st.write("annual savings is", savings_per_year, "$")

payback = payback_period(initial_cost=initial_cost, savings_per_year=savings_per_year)
if payback is None:
    st.warning("No payback at these inputs: annual labor savings are zero or negative, "
               "so the system never earns back its cost. Check current pickers, wage, "
               "and operators per workstation.")
else:
    st.write("payback period is", payback, "(years)")

return_on_investment = roi(
    roi_years=roi_years,
    savings_per_year=savings_per_year,
    initial_cost=initial_cost,
)
if return_on_investment is None:
    st.warning("ROI can't be calculated: the upfront cost is $0. Check the robot, workstation and "
               "integration costs and the order volume.")
else:
    st.write("ROI is", return_on_investment, "(%)")
