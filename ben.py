import time

def do_work(n):
    total = 0
    for i in range(n):
        total = total + i * i
    return total

sizes = [1000000, 5000000, 10000000, 20000000]

for size in sizes:
    times = []
    for run in range(3):
        start = time.time()
        do_work(size)
        end = time.time()
        times.append(end - start)

    average = sum(times) / 3
    per_million = average / (size / 1000000)
    print(size, "iterations: average", round(average, 4), "s, per million", round(per_million, 4), "s")