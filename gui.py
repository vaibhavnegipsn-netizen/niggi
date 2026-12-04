import streamlit as sl
import pandas as pd
import matplotlib.pyplot as plt

from fcfs import fcfs
from sjf import sjf
from sjfpremtion import srtf

sl.set_page_config(page_title="CPU Scheduling Visualizer",
                   layout="wide")

sl.title("CPU Scheduling Visualizer")

algorithm = sl.selectbox("Select Algorithm",
                         ["FCFS", "SJF", "SRTF"])

n = sl.number_input("Number of Processes",
                    min_value=1, step=1)

process = []
arrival_time = []
burst_time = []

# Collect user inputs

for i in range(n):

    p = "P" + str(i + 1)
    process.append(p)

    sl.subheader(p)

    col1, col2 = sl.columns(2)

    with col1:
        at = sl.number_input("Arrival Time",
                             min_value=0,
                             step=1,
                             key="at" + str(i))

    with col2:
        bt = sl.number_input("Burst Time",
                             min_value=1,
                             step=1,
                             key="bt" + str(i))

    arrival_time.append(at)
    burst_time.append(bt)

# Solve the numerical

if sl.button("Solve"):

    if algorithm == "FCFS":

        results, gantt_chart, avg_tat, avg_wt, cpu_utilization = fcfs(
            process, arrival_time, burst_time)

    elif algorithm == "SJF":

        results, gantt_chart, avg_tat, avg_wt, cpu_utilization = sjf(
            process, arrival_time, burst_time)

    elif algorithm == "SRTF":

        results, gantt_chart, avg_tat, avg_wt, cpu_utilization = srtf(
            process, arrival_time, burst_time)

    # Results table

    sl.subheader("Results")

    table = pd.DataFrame(
        results,
        columns=["Process", "AT", "BT", "CT", "TAT", "WT", "RT"]
    )

    sl.dataframe(table, hide_index=True)

    # Average calculations

    col1, col2, col3 = sl.columns(3)

    col1.metric("Average TAT", round(avg_tat, 2))
    col2.metric("Average WT", round(avg_wt, 2))
    col3.metric("CPU Utilization",
                str(round(cpu_utilization, 2)) + "%")

    # Gantt chart

    sl.subheader("Gantt Chart")

    fig, ax = plt.subplots(figsize=(10, 2))

    time_points = [0]

    for p, st, ct in gantt_chart:

        if p == "Idle":
            color = "gray"
        else:
            color = "steelblue"

        ax.barh(0, ct - st,
                left=st,
                height=0.5,
                color=color,
                edgecolor="black")

        ax.text((st + ct) / 2, 0, p,
                ha="center",
                va="center",
                color="white")

        time_points.append(ct)

    ax.set_xticks(time_points)
    ax.set_yticks([])
    ax.set_xlabel("Time")
    ax.set_xlim(0, gantt_chart[-1][2])

    sl.pyplot(fig)
    plt.close(fig)