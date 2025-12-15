# config.py
import os

# Randomness and output
RANDOM_SEED = 42
RESULTS_DIR = "results"

# Simulation horizon
SIM_YEARS = 5
SEMESTER_DAYS = 150   # 5 months ≈ 150 days
REST_DAYS = 60        # 2 months rest
DAYS_PER_YEAR = 2 * SEMESTER_DAYS + REST_DAYS
SIM_DAYS = SIM_YEARS * DAYS_PER_YEAR   # total days in 5 years

# Base rates
#Based on industry benchmarks, IT service desks typically receive 0.5–1.5 tickets per user per month.
# For a university LMS with ~10,000 users, this translates to 5,000–15,000 tickets monthly,
# or 160–500 per day. Since not all tickets are true software defects, 
# we conservatively assume ~10–15% represent actual bugs. 
# This yields a base bug arrival rate of ~20–30 per day, which we adopted in our simulation model.

BASE_ARRIVAL_RATE = 25        # normal weekday arrivals per day
MEAN_SERVICE_DAYS = 2/24.0   # mean service time in days (2 hours ≈ 0.083 days)

# Scenarios
SCENARIOS = [1, 2, 3, 4]
SAMPLE_INTERVAL_DAYS = 1.0   # sample backlog once per day

# Multipliers for different day categories
ARRIVAL_MULTIPLIERS = {
    "normal_weekday": 1.0,
    "weekend": 0.25,
    "reporting": 1.2,
    "registration": 2.5,
    "early_test": 1.3,
    "mid_exam_weekday": 1.5,
    "mid_exam_weekend": 0.4,
    "assessment_weekday": 1.6,
    "assessment_weekend": 0.4,
    "project_weekday": 1.4,
    "project_weekend": 0.3,
    "final_exam_weekday": 1.8,
    "final_exam_weekend": 0.5,
    "grade_report": 1.6,
    "grade_release": 2.2,
    "cooldown": 0.8,
    "clearance_weekday": 1.2,
    "clearance_weekend": 0.3,
    "rest": 0.1,
}

# Semester timeline (day ranges mapped to categories)
SEMESTER_TIMELINE = [
    ("reporting", range(0, 3)),            # 3 days
    ("registration", range(3, 7)),         # 4 days
    ("early_test", range(24, 31)),         # 1 week
    ("mid_exam", range(60, 74)),           # 14 days
    ("assessment", range(90, 104)),        # 14 days
    ("project", range(104, 111)),          # 7 days
    ("final_exam", range(120, 134)),       # 14 days
    ("grade_report", [134]),               # 1 day
    ("grade_release", [135]),              # 1 day
    ("cooldown", [136, 137]),              # 2 days
    ("clearance", range(138, 143)),        # 5 days
    # Remaining days default to normal teaching
]