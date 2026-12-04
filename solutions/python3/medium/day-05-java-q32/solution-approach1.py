# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/day-05-java-q32/problem?isFullScreen=true
# Problem     Pattern-10
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-04, 03:55 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n= int(input())
x=1
for i in range(n):
    for j in range(i+1):
        print(f'{x:02d}',end='\t')
        x+=1
    print()
