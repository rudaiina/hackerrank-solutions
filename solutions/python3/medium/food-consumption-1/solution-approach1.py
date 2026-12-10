# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/food-consumption-1/problem?isFullScreen=true
# Problem     Food Consumption 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 12:16 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
rats=int(input())
unit=int(input())
n=int(input())
l=list(map(int,input().split()))
r=rats*unit
total=0
if l!=[] and n!=0 and rats!=0 and unit!=0:
    for i in range(n):
        if total<r:
            total+=l[i]
            index=i
    if total>=r:
        print(f"Amount of food in 1st {index+1} houses is sufficient for all the rats")
    else:
        print(0)
else:
    print(-1)
