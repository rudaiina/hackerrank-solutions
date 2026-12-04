# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-08/problem?isFullScreen=true
# Problem     Pattern-08
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-04, 03:47 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
for i in range(1,n+1):
    for j in range(1,n+1):
        if j==1 or j==n:
            print('+',end='')
        elif i==(n//2)+1:
            print('$',end='')
        else:
            print(' ',end='')
    print()
