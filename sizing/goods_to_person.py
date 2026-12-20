from math import ceil


def required_peak_totes(orders_per_day, lines_per_order, hours_per_shift,
                             shifts_per_day, peak_multiplier):

    peak_totes_per_hour = ((orders_per_day * lines_per_order) /
                           (hours_per_shift * shifts_per_day) * peak_multiplier)
    return peak_totes_per_hour


def required_peak_units(orders_per_day, lines_per_order, units_per_line,
                        hours_per_shift, shifts_per_day, peak_multiplier):

    peak_units_per_hour = (orders_per_day * lines_per_order * units_per_line /
                           (hours_per_shift * shifts_per_day) * peak_multiplier)
    return peak_units_per_hour


def workstations_required(peak_units_per_hour, picks_per_workstation):

    workstations = ceil(peak_units_per_hour / picks_per_workstation)

    return workstations


def robot_fleet_size(peak_totes_per_hour, totes_per_trip, full_cycle_time, utilization_factor):
    number_of_robots = ceil((peak_totes_per_hour / totes_per_trip) /
                            (3600 / full_cycle_time * utilization_factor))

    return number_of_robots


