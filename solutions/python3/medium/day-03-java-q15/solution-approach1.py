# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q15/problem?isFullScreen=true
# Problem     Leap Year or Not
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 03:35 p.m.
# ──────────────────────────────────────────────────

year=int(input())
if year%4==0 and year%100!=0:
    print(f"The Given Year {year} is a Leap Year.")
elif year%400==0:
    print(f"The Given Year {year} is a Leap Year.")
else:
    print(f"The Given Year {year} is Not a Leap Year.")
