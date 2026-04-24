#!/usr/bin/env python3
import sys

for line in sys.stdin:
    # Skip header
    if "Name" in line:
        continue

    data = line.strip().split(',')

    try:
        club = data[3]        # Club column
        rating = float(data[4])  # Overall rating

        print(f"{club}\t{rating}")

    except:
        continue