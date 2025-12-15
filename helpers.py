# helpers.py (or inside your simulation file)
import config

def is_weekend(day_index):
    # Simple check: every 7th and 6th day are weekend (Sat=5, Sun=6 if day 0 is Monday)
    weekday = day_index % 7
    return weekday in (5, 6)

def get_lambda_for_day(day_index):
    """
    Return the arrival rate λ for the given simulation day.
    Uses BASE_ARRIVAL_RATE × multiplier from config.
    """
    semester_day = day_index % config.SEMESTER_DAYS

    # Check timeline categories
    for category, days in config.SEMESTER_TIMELINE:
        if semester_day in days:
            if category == "mid_exam":
                return config.BASE_ARRIVAL_RATE * (
                    config.ARRIVAL_MULTIPLIERS["mid_exam_weekday"]
                    if not is_weekend(day_index)
                    else config.ARRIVAL_MULTIPLIERS["mid_exam_weekend"]
                )
            elif category == "assessment":
                return config.BASE_ARRIVAL_RATE * (
                    config.ARRIVAL_MULTIPLIERS["assessment_weekday"]
                    if not is_weekend(day_index)
                    else config.ARRIVAL_MULTIPLIERS["assessment_weekend"]
                )
            elif category == "project":
                return config.BASE_ARRIVAL_RATE * (
                    config.ARRIVAL_MULTIPLIERS["project_weekday"]
                    if not is_weekend(day_index)
                    else config.ARRIVAL_MULTIPLIERS["project_weekend"]
                )
            elif category == "final_exam":
                return config.BASE_ARRIVAL_RATE * (
                    config.ARRIVAL_MULTIPLIERS["final_exam_weekday"]
                    if not is_weekend(day_index)
                    else config.ARRIVAL_MULTIPLIERS["final_exam_weekend"]
                )
            elif category == "clearance":
                return config.BASE_ARRIVAL_RATE * (
                    config.ARRIVAL_MULTIPLIERS["clearance_weekday"]
                    if not is_weekend(day_index)
                    else config.ARRIVAL_MULTIPLIERS["clearance_weekend"]
                )
            else:
                # Single-day categories (reporting, registration, grade_report, grade_release, cooldown)
                return config.BASE_ARRIVAL_RATE * config.ARRIVAL_MULTIPLIERS[category]

    # If not in timeline, default to normal teaching or weekend
    if is_weekend(day_index):
        return config.BASE_ARRIVAL_RATE * config.ARRIVAL_MULTIPLIERS["weekend"]
    else:
        return config.BASE_ARRIVAL_RATE * config.ARRIVAL_MULTIPLIERS["normal_weekday"]