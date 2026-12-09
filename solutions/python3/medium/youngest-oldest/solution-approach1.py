# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/youngest-oldest/problem?isFullScreen=true
# Problem     Youngest-oldest
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:07 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=list(map(int,input().split()))
y,o=99,0
for i in l:
    if i>o:
        o=i
    if i<y:
        y=i
print(f"Youngest={y}\nOldest={o}")
        
