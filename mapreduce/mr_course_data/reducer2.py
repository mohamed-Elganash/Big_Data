#!/usr/bin/env python3

import sys
import statistics

city_data = {}

# =========================
# Read mapper output
# =========================

for line in sys.stdin:

    city, score = line.strip().split('\t')

    score = int(score)

    # First appearance of city
    if city not in city_data:

        city_data[city] = []

    city_data[city].append(score)


# =========================
# Sort by total score
# =========================

sorted_cities = sorted(
    city_data.items(),
    key=lambda x: sum(x[1]),
    reverse=True
)


# =========================
# Print results
# =========================

for city, scores in sorted_cities:

    total = sum(scores)

    count = len(scores)

    mean = statistics.mean(scores)

    # avoid error if only one value
    std = statistics.stdev(scores) if len(scores) > 1 else 0

    print(
        f"{city}\t"
        f"count = {count}\t"
        f"mean = {mean:.2f}\t"
        f"std = {std:.2f}"
    )
