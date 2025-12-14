# main.py
import os
import pandas as pd
from config import *
from utils import ensure_dir
from simulation import run_simulation
from plotting import (
    plot_backlog, plot_waiting_hist,
    plot_utilization, plot_comparison_backlog
)


def main():
    ensure_dir(RESULTS_DIR)

    summary_rows = []
    utilization_map = {}
    multi_backlogs = {}

    for dev_count in SCENARIOS:
        print(f"\nRunning simulation with {dev_count} developer(s)...")
        res = run_simulation(
            arrival_rate_per_day=ARRIVAL_RATE_PER_DAY,
            mean_service_hours=MEAN_SERVICE_HOURS,
            num_devs=dev_count,
            sim_time_hours=SIM_TIME,
            sample_interval_hours=SAMPLE_INTERVAL_HOURS,
            seed=RANDOM_SEED + dev_count
        )

        # Save raw data
        df = res['df_bugs'].copy()
        df['scenario_devs'] = dev_count
        csv_path = os.path.join(RESULTS_DIR, f"raw_data_dev{dev_count}.csv")
        df.to_csv(csv_path, index=False)

        # Plots
        plot_backlog(res['backlog_df'],
                     os.path.join(RESULTS_DIR, f"backlog_vs_time_dev{dev_count}.png"),
                     title=f"Backlog Over Time ({dev_count} Developer(s))")

        plot_waiting_hist(df,
                          os.path.join(RESULTS_DIR, f"waiting_time_dist_dev{dev_count}.png"),
                          title=f"Waiting Time Distribution ({dev_count} dev(s))")

        # Collect for comparison
        summary_rows.append({
            'dev_count': dev_count,
            'arrivals': res['arrivals_total'],
            'completed': res['completed_total'],
            'backlog_end': res['leftover'],
            'utilization': res['utilization']
        })
        utilization_map[dev_count] = res['utilization']
        multi_backlogs[f"{dev_count} dev(s)"] = res['backlog_df']

    # Final comparison plots
    plot_utilization(utilization_map, os.path.join(RESULTS_DIR, "utilization_comparison.png"))
    plot_comparison_backlog(multi_backlogs,
                            os.path.join(RESULTS_DIR, "comparison_backlog.png"),
                            title=f"Backlog Comparison (λ={ARRIVAL_RATE_PER_DAY}/day, μ={1/MEAN_SERVICE_HOURS:.1f}/h)")

    # Summary + all raw data
    pd.DataFrame(summary_rows).to_csv(os.path.join(RESULTS_DIR, "summary.csv"), index=False)
    all_dfs = [pd.read_csv(os.path.join(RESULTS_DIR, f"raw_data_dev{d}.csv")) for d in SCENARIOS]
    pd.concat(all_dfs, ignore_index=True).to_csv(os.path.join(RESULTS_DIR, "raw_data_all_scenarios.csv"), index=False)

    print("\nAll simulations completed! Results saved in:", RESULTS_DIR)


if __name__ == "__main__":
    main()