# processes.py
from model import *

def bug_arrival(env, arrival_rate_per_hour, queue, stats, rng):
    bug_id = 0
    while True:
        if arrival_rate_per_hour <= 0:
            return
        interarrival = rng.exponential(1.0 / arrival_rate_per_hour)
        yield env.timeout(interarrival)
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
        service_time = rng.exponential(mean_service_hours)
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