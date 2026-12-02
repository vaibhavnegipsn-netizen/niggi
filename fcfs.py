def fcfs(process, arrival_time, burst_time):

    n = len(process)

    data = list(zip(process, arrival_time, burst_time))
    data.sort(key=lambda x: x[1])

    ct = 0
    total_tat = 0
    total_wt = 0
    gantt_chart = []
    results = []

    for p, at, bt in data:

        if ct < at:
            gantt_chart.append(("Idle", ct, at))
            ct = at

        st = ct
        ct = ct + bt

        tat = ct - at
        wt = tat - bt
        rt = st - at

        gantt_chart.append((p, st, ct))
        results.append((p, at, bt, ct, tat, wt, rt))

        total_tat = total_tat + tat
        total_wt = total_wt + wt

    avg_tat = total_tat / n
    avg_wt = total_wt / n

    cpu_utilization = (sum(burst_time) / ct) * 100

    return results, gantt_chart, avg_tat, avg_wt, cpu_utilization