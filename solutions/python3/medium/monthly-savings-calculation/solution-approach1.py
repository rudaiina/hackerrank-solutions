# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/monthly-savings-calculation/problem?isFullScreen=true
# Problem     Monthly Savings Calculation
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 04:20 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
a,b,c,d=map(int,input().split())
print(f"Total Expenses: {b+c+d}\nMonthly Savings: {a-(b+c+d)}\nAnnual Savings: {(a-(b+c+d))*12}")
