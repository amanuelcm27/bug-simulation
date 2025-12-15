from model import *
from helpers import get_lambda_for_day
import config
import math   # added for lognormal parameter calculation

def bug_arrival(env, queue, stats, rng):
    bug_id = 0
    while True:
        # Convert simulation time (in hours) to day index
        current_day = int(env.now // 24)
        lam = get_lambda_for_day(current_day)

        if lam <= 0:
            return

        # Interarrival time is sampled in days, then converted to hours for SimPy
        interarrival_days = rng.exponential(1.0 / lam)
        interarrival_hours = interarrival_days * 24
        yield env.timeout(interarrival_hours)

        bug_id += 1
        bug = Bug(bug_id, env.now)
        queue.put(bug)
        stats['arrivals'] += 1


def developer_worker(env, name, queue, stats, rng, mean_service_hours):
    while True:
        bug = yield queue.get()
        if bug is None:
            continue

        bug.start = env.now

        # --- UPDATED: use lognormal distribution for service times ---
        # Lognormal parameters:
        # mean_service_hours ≈ 2 hours (0.083 days)
        # sigma controls skew (fatness of tail). 0.9 is a good starting point.
        sigma = 0.9
        mu = math.log(mean_service_hours) - (sigma**2) / 2
        service_time = rng.lognormal(mu, sigma)

        bug.service_time = service_time

        stats['in_service_count'] += 1
        yield env.timeout(service_time)
        stats['in_service_count'] -= 1

        bug.end = env.now
        stats['completed_bugs'].append(bug)


def sample_backlog(env, queue, stats, sample_interval, backlog_time_series):
    while True:
        backlog = queue.length() + stats['in_service_count']
        backlog_time_series.append(
            (env.now, backlog, queue.length(), stats['in_service_count'])
        )
        yield env.timeout(sample_interval)