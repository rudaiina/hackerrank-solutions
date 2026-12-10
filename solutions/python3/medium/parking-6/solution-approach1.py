# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/parking-6/problem?isFullScreen=true
# Problem     Parking 6
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 04:06 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
r=int(input())
c=int(input())
l=[]
for i in range(r):
    l.append(list(map(int,input().split())))
index,m=-1,0
for i in range(r):
    s=0
    for j in range(c):
        s+=l[i][j]
    if m<s:
        m=s
        index=i
print(f"Row {index+1} has maximum number of 1's")
