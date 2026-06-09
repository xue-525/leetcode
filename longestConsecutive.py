def merge(intervals):
    intervals.sort(key=lambda x: x[0])

    result = [intervals[0]]

    for i in range(1, len(intervals)):
        cur_start, cur_end = intervals[i]
        last_start, last_end = result[-1]

        if cur_start <= last_end:
            result[-1][1] = max(last_end, cur_end)

        else:
            result.append(intervals[i])
        
    return result

intervals1 = [[1,3],[2,6],[8,10],[15,18]]
print(merge(intervals1))
