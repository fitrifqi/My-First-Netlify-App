import csv
import matplotlib.pyplot as plt

# Reads benchmark_results.csv exported from the website ("Export CSV" button)
# Install matplotlib first if needed: pip install matplotlib

CSV_FILE = "benchmark_results.csv"

iter_x, iter_y = [], []
rec_x, rec_y = [], []
w_values = set()

with open(CSV_FILE, mode="r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        n = int(row["n"])
        w_values.add(int(row["W"]))

        if row["iterative_ms"]:
            iter_x.append(n)
            iter_y.append(float(row["iterative_ms"]))

        if row["recursive_ms"] and row["recursive_status"] != "STACK_OVERFLOW":
            rec_x.append(n)
            rec_y.append(float(row["recursive_ms"]))

# Sort each series by n so lines always draw left to right
if iter_x:
    iter_x, iter_y = zip(*sorted(zip(iter_x, iter_y)))
if rec_x:
    rec_x, rec_y = zip(*sorted(zip(rec_x, rec_y)))

w_label = f" (W = {next(iter(w_values))})" if len(w_values) == 1 else ""

plt.figure(figsize=(7.5, 4.6))

if iter_x:
    plt.plot(iter_x, iter_y, color="green", label="Iterative DP")
if rec_x:
    plt.plot(rec_x, rec_y, color="red", label="Recursive Memoization")

plt.xlabel("x - axis: Input Size (n)")
plt.ylabel("y - axis: Running Time (ms)")
plt.title(f"0/1 Knapsack Running Time Comparison{w_label}")
plt.legend()
plt.tight_layout()
plt.savefig("running_time_comparison.png", dpi=150)
plt.show()
