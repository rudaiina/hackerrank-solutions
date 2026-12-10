# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/sum-of-zig-zag-6/problem?isFullScreen=true
# Problem     Sum of Zig-Zag 6
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 02:31 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
r=int(input())
c=int(input())
l=[]
for i in range(r):
    l.append(list(map(int,input().split())))
s=0
for i in range(r):
    for j in range(c):
        if i==0 or i==r-1 or j==c-i-1:
            s+=l[i][j]
print("Sum of Zig-Zag pattern is",s)
