import streamlit as st
from sizing.goods_to_person import (required_peak_totes, required_peak_units,
                                    workstations_required, robot_fleet_size)
from sizing.finance import (upfront_cost, annual_savings, payback_period, roi)

st.set_page_config(layout="wide")
st.title("Warehouse Automation Sizing & ROI Calculator")
st.info("Default values describe an illustrative example site. They are not customer data, a quote or vendor "
        "specifications. Replace them with your site's numbers.")

# ---------------- Inputs (sidebar) ----------------
st.sidebar.header("Order profile")
orders_per_day = st.sidebar.number_input("Orders per day", min_value=0, value=8000, step=20)
lines_per_order = st.sidebar.number_input("Lines per order", min_value=0.0, value=2.5, step=0.25)
units_per_line = st.sidebar.number_input("Units per line", min_value=1.0, value=1.5, step=0.25)
peak_multiplier = st.sidebar.number_input("Peak multiplier", min_value=1.0, value=1.6, step=0.05)

st.sidebar.header("Operations")
hours_per_shift = st.sidebar.number_input("Hours per shift", min_value=0.25, value=8.0, step=0.25)
shifts_per_day = st.sidebar.number_input("Shifts per day", min_value=1, value=2, step=1)
operating_days_per_year = st.sidebar.number_input("Operating days per year", min_value=1, max_value=365,
                                                  value=300, step=1)

st.sidebar.header("Robot system")
picks_per_workstation = st.sidebar.number_input("Picks per workstation (units/hr)", min_value=1, value=350, step=1)
totes_per_trip = st.sidebar.number_input("Totes per trip", min_value=1, value=4, step=1)
full_cycle_time = st.sidebar.number_input("Full cycle time (seconds per trip)", min_value=1, value=300, step=1)
utilization_factor = st.sidebar.number_input("Utilization factor (0-1)", min_value=0.01, max_value=1.0,
                                             value=0.8, step=0.01)

st.sidebar.header("Cost & labor")
robot_unit_cost = st.sidebar.number_input("Robot unit cost ($)", min_value=0, value=40000, step=100)
workstation_cost = st.sidebar.number_input("Workstation unit cost ($)", min_value=0, value=60000, step=100)
integration_cost = st.sidebar.number_input("Integration cost ($, one-time)", min_value=0, value=500000, step=1000)
current_manual_pickers = st.sidebar.number_input("Current manual pickers (per shift)", min_value=1, value=25, step=1)
operators_per_workstation = st.sidebar.number_input("Operators per workstation", min_value=1, value=1, step=1)
fully_loaded_hourly_wage = st.sidebar.number_input("Fully loaded hourly wage ($/hr)", min_value=0.0, value=28.0, step=0.10)
roi_years = st.sidebar.number_input("ROI period (years)", min_value=0.25, value=3.0, step=0.25)

# ---------------- Calculations (must run before results are shown) ----------------
peak_totes_per_hour = required_peak_totes(
    orders_per_day=orders_per_day,
    lines_per_order=lines_per_order,
    hours_per_shift=hours_per_shift,
    shifts_per_day=shifts_per_day,
    peak_multiplier=peak_multiplier,
)
peak_units_per_hour = required_peak_units(
    orders_per_day=orders_per_day,
    lines_per_order=lines_per_order,
    units_per_line=units_per_line,
    hours_per_shift=hours_per_shift,
    shifts_per_day=shifts_per_day,
    peak_multiplier=peak_multiplier,
)
workstations = workstations_required(
    peak_units_per_hour=peak_units_per_hour,
    picks_per_workstation=picks_per_workstation,
)
number_of_robots = robot_fleet_size(
    peak_totes_per_hour=peak_totes_per_hour,
    totes_per_trip=totes_per_trip,
    full_cycle_time=full_cycle_time,
    utilization_factor=utilization_factor,
)
initial_cost = upfront_cost(
    number_of_robots=number_of_robots,
    robot_unit_cost=robot_unit_cost,
    workstations_needed=workstations,
    workstation_cost=workstation_cost,
    integration_cost=integration_cost,
)
savings_per_year = annual_savings(
    current_manual_pickers=current_manual_pickers,
    hours_per_shift=hours_per_shift,
    shifts_per_day=shifts_per_day,
    fully_loaded_hourly_wage=fully_loaded_hourly_wage,
    workstations_needed=workstations,
    operators_per_workstation=operators_per_workstation,
    operating_days_per_year=operating_days_per_year,
)
payback = payback_period(initial_cost=initial_cost, savings_per_year=savings_per_year)
return_on_investment = roi(
    roi_years=roi_years,
    savings_per_year=savings_per_year,
    initial_cost=initial_cost,
)

# ---------------- Results ----------------

st.header("Results")

st.subheader("Sizing")
one, two, three, four = st.columns(4)
one.metric("Peak totes per hour", f"{peak_totes_per_hour:,.0f}")
two.metric("Peak units per hour", f"{peak_units_per_hour:,.0f}")
three.metric("Workstations required", f"{workstations:,.0f}")
four.metric("Robots required", f"{number_of_robots:,.0f}")


st.subheader("Finance")
one, two = st.columns(2)
one.metric("Upfront cost", f"${initial_cost:,.0f}")
two.metric("Annual savings ($/yr)", f"${savings_per_year:,.0f}")

one, two = st.columns(2)
if payback is None:
    st.warning("No payback at these inputs: annual labor savings are zero or negative, "
               "so the system never earns back its cost. Check current pickers, wage, "
               "and operators per workstation.")
else:
    one.metric("Payback period (years)",f"{payback:,.2f}")

if return_on_investment is None:
    st.warning("ROI can't be calculated: the upfront cost is $0. Check the robot, workstation and "
               "integration costs and the order volume.")
else:
    two.metric("ROI", f"{return_on_investment:,.2f}%")


# ---------------- Inputs used (for screenshots / sharing) ----------------
with st.expander("Inputs used"):
    st.subheader("Order profile")
    st.write("Orders per day:", orders_per_day)
    st.write("Lines per order:", lines_per_order)
    st.write("Units per line:", units_per_line)
    st.write("Peak multiplier:", peak_multiplier)

    st.subheader("Operations")
    st.write("Hours per shift:", hours_per_shift)
    st.write("Shifts per day:", shifts_per_day)
    st.write("Operating days per year:", operating_days_per_year)

    st.subheader("Robot system")
    st.write("Picks per workstation (units/hr):", picks_per_workstation)
    st.write("Totes per trip:", totes_per_trip)
    st.write("Full cycle time (s/trip):", full_cycle_time)
    st.write("Utilization factor:", utilization_factor)

    st.subheader("Cost & labor")
    st.write("Robot unit cost ($):", robot_unit_cost)
    st.write("Workstation unit cost ($):", workstation_cost)
    st.write("Integration cost ($):", integration_cost)
    st.write("Current manual pickers:", current_manual_pickers)
    st.write("Operators per workstation:", operators_per_workstation)
    st.write("Fully loaded hourly wage ($/hr):", fully_loaded_hourly_wage)
    st.write("ROI period (years):", roi_years)