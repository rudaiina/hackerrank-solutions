# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/time-23-1/problem?isFullScreen=true
# Problem     Time 23
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 04:01 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
h=int(input())
m=int(input())
s=int(input())
print(f"Total Number of hours is {h+(m//60)}\nTotal Number of minutes is {m%60+(s//60)}\nTotal Number of seconds is {s%60}")
