# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/cruise-1/problem?isFullScreen=true
# Problem     Cruise 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 04:15 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
entry=list(map(int,input().split()))
exit=list(map(int,input().split()))
total,m=0,0
for i in range(n):
    total=total+entry[i]-exit[i]
    if m<total:
        m=total
print(f"Maximum number of guests within {n} hours is {m}")
