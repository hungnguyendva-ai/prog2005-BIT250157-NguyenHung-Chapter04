def avgs(d):
    if not d:
        return 0
    return sum(d.values()) / len(d)

d = {"An": 8.5, "Bình": 7.0, "Cường": 9.0}
avg = avgs(d)