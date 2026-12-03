# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q29/problem?isFullScreen=true
# Problem     Series-02
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 11:34 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
print(f'Number series from 1 to {n} is',end=' ')
for i in range(1,n+1):
    print(i*2,end=' ')
