# simulation.py
import simpy
import pandas as pd
import numpy as np
from model import BugQueue
from processes import bug_arrival, developer_worker, sample_backlog


def run_simulation(arrival_rate_per_day,
                   mean_service_hours,
                   num_devs,
                   sim_time_hours,
                   sample_interval_hours=1.0,
                   seed=None):
    rng = np.random.default_rng(seed)
    arrival_rate_per_hour = arrival_rate_per_day / 24.0

    env = simpy.Environment()
    queue = BugQueue(env)

    stats = {
        'arrivals': 0,
        'completed_bugs': [],
        'in_service_count': 0
    }
    backlog_time_series = []

    # Start processes
    env.process(bug_arrival(env, arrival_rate_per_hour, queue, stats, rng))
    for i in range(num_devs):
        env.process(developer_worker(env, f"dev{i+1}", queue, stats, rng, mean_service_hours))
    env.process(sample_backlog(env, queue, stats, sample_interval_hours, backlog_time_series))

    # Run
    env.run(until=sim_time_hours)

    # Post-process results
    completed = stats['completed_bugs']
    rows = []
    for b in completed:
        wait = (b.start - b.arrival) if b.start is not None else None
        rows.append({
            'id': b.id,
            'arrival': b.arrival,
            'start': b.start,
            'end': b.end,
            'wait': wait,
            'service': b.service_time
        })
    df_bugs = pd.DataFrame(rows)

    arrivals_total = stats['arrivals']
    completed_total = len(df_bugs)
    leftover = arrivals_total - completed_total
    total_busy_time = df_bugs['service'].sum() if not df_bugs.empty else 0.0
    utilization = total_busy_time / (num_devs * sim_time_hours) if num_devs > 0 else 0.0

    backlog_df = pd.DataFrame(backlog_time_series,
                              columns=['time', 'backlog_total', 'queue_length', 'in_service'])

    return {
        'df_bugs': df_bugs,
        'backlog_df': backlog_df,
        'arrivals_total': arrivals_total,
        'completed_total': completed_total,
        'leftover': leftover,
        'total_busy_time': total_busy_time,
        'utilization': utilization
    }