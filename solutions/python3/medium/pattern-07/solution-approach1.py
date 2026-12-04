# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-07/problem?isFullScreen=true
# Problem     Pattern-07
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-04, 03:40 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
for i in range(1,2*n):
    for j in range(1,n+1):
        if j<=n-i or j<=i-n:
            print(' ',end='')
        else:
            print('*',end='')
    print()
