# plotting.py
import matplotlib.pyplot as plt


def plot_backlog(backlog_df, outpath, title=None):
    plt.figure(figsize=(10, 4))
    plt.plot(backlog_df['time'], backlog_df['backlog_total'], label='Total backlog')
    plt.plot(backlog_df['time'], backlog_df['queue_length'], label='Waiting in queue')
    plt.plot(backlog_df['time'], backlog_df['in_service'], label='In service')
    plt.xlabel('Time (hours)')
    plt.ylabel('Number of bugs')
    if title:
        plt.title(title)
    plt.legend()
    plt.tight_layout()
    plt.savefig(outpath)
    plt.close()


def plot_waiting_hist(df_bugs, outpath, title=None):
    if df_bugs.empty:
        print("No completed bugs for waiting time histogram.")
        return
    plt.figure(figsize=(6, 4))
    waits = df_bugs['wait'].dropna()
    plt.hist(waits, bins=30, edgecolor='black')
    plt.xlabel('Waiting time (hours)')
    plt.ylabel('Count')
    if title:
        plt.title(title)
    plt.tight_layout()
    plt.savefig(outpath)
    plt.close()


def plot_utilization(util_map, outpath):
    devs = list(util_map.keys())
    utils = [util_map[d] for d in devs]
    plt.figure(figsize=(6, 4))
    bars = plt.bar([str(d) for d in devs], utils, color='skyblue', edgecolor='black')
    plt.xlabel('Number of Developers')
    plt.ylabel('Utilization')
    plt.title('Developer Utilization by Team Size')
    plt.ylim(0, 1.0)
    for bar, val in zip(bars, utils):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.02,
                 f"{val:.3f}", ha='center', va='bottom')
    plt.tight_layout()
    plt.savefig(outpath)
    plt.close()


def plot_comparison_backlog(multi_backlogs, outpath, title=None):
    plt.figure(figsize=(10, 5))
    for label, df in multi_backlogs.items():
        plt.plot(df['time'], df['backlog_total'], label=label)
    plt.xlabel('Time (hours)')
    plt.ylabel('Total Backlog')
    if title:
        plt.title(title)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(outpath)
    plt.close()