# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/sum-of-boundaries-1/problem?isFullScreen=true
# Problem     Sum of Boundaries 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 02:37 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
r=int(input())
c=int(input())
l=[]
s=0
for i in range(r):
    l.append(list(map(int,input().split())))
for i in range(r):
    for j in range(c):
        if i==0 or j==0 or i==r-1 or j==c-1:
            s+=l[i][j]
print("Sum of boundary is",s)
