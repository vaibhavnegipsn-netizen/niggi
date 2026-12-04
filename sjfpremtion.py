def srtf(process, arrival_time, burst_time):

    n = len(process)

    remaining_time = burst_time.copy()
    ct = 0
    completed = 0
    total_tat = 0
    total_wt = 0
    gantt_chart = []
    results = []
    starting_time = [-1] * n
    while completed < n:

        ready = []

        for i in range(n):
            if arrival_time[i] <= ct and remaining_time[i] > 0:
                ready.append(i)

        if len(ready) == 0:
            gantt_chart.append(("Idle", ct, ct + 1))
            ct = ct + 1
            continue

        ready.sort(key=lambda x: (remaining_time[x], arrival_time[x]))

        i = ready[0]

        if starting_time[i] == -1:
            starting_time[i] = ct

        st = ct

        remaining_time[i] = remaining_time[i] - 1
        ct = ct + 1

        gantt_chart.append((process[i], st, ct))

        if remaining_time[i] == 0:

            at = arrival_time[i]
            bt = burst_time[i]

            tat = ct - at
            wt = tat - bt
            rt = starting_time[i] - at

            results.append((process[i], at, bt, ct, tat, wt, rt))

            total_tat = total_tat + tat
            total_wt = total_wt + wt

            completed = completed + 1

    avg_tat = total_tat / n
    avg_wt = total_wt / n
    cpu_utilization = (sum(burst_time) / ct) * 100
    merged_gantt = []

    for p, st, end in gantt_chart:

        if len(merged_gantt) > 0 and merged_gantt[-1][0] == p:

            old_p, old_st, old_end = merged_gantt[-1]
            merged_gantt[-1] = (old_p, old_st, end)

        else:
            merged_gantt.append((p, st, end))

    return results, merged_gantt, avg_tat, avg_wt, cpu_utilization