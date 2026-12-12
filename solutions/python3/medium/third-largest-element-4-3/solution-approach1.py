# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/third-largest-element-4-3/problem?isFullScreen=true
# Problem     Third Largest Element 4
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 11:54 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=list(map(int,input().split()))
m1=float('-inf')
m2=float('-inf')
m3=float('-inf')
for i in l:
    if i>m1:
        m3=m2
        m2=m1
        m1=i
    elif i>m2 and i<m1:
        m3=m2
        m2=i
    elif i>m3 and i<m2:
        m3=i
print(m3 if m3!=float('-inf') else -1)
