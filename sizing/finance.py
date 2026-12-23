from math import ceil


def upfront_cost(number_of_robots, robot_unit_cost, workstations_needed, workstation_cost, integration_cost):
    initial_cost = (number_of_robots * robot_unit_cost) + (workstations_needed * workstation_cost) + integration_cost

    return initial_cost


def annual_savings(current_manual_pickers, hours_per_shift, shifts_per_day, fully_loaded_hourly_wage,
                   workstations_needed, operators_per_workstation, operating_days_per_year):
    savings_per_year = ((current_manual_pickers * hours_per_shift * shifts_per_day * fully_loaded_hourly_wage)
                        - (workstations_needed * operators_per_workstation * hours_per_shift * shifts_per_day
                           * fully_loaded_hourly_wage)) * operating_days_per_year

    return savings_per_year


def payback_period(initial_cost, savings_per_year):
    if savings_per_year <= 0:
        return None

    payback = initial_cost / savings_per_year

    return payback


def roi(roi_years, savings_per_year, initial_cost):
    if initial_cost <= 0:
        return None

    return_on_investment = ((roi_years * savings_per_year) - initial_cost) * 100 / initial_cost

    return return_on_investment
