#!/usr/bin/env python3
import sys

current_club = None
total = 0
count = 0

for line in sys.stdin:
    club, rating = line.strip().split('\t')
    rating = float(rating)

    if current_club == club:
        total += rating
        count += 1
    else:
        if current_club:
            print(f"{current_club}\t{total / count}")
        current_club = club
        total = rating
        count = 1

# Print last club result
if current_club:
    print(f"{current_club}\t{total / count}")