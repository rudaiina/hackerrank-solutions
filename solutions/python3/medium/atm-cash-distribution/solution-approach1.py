# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/atm-cash-distribution/problem?isFullScreen=true
# Problem     ATM Cash Distribution
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 04:28 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
a=n//500
n=n-(a*500)
b=n//200
n=n-(b*200)
c=n//50
print(f"500 Notes: {a}\n200 Notes: {b}\n50 Notes: {c}")
