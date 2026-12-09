# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-05/problem?isFullScreen=true
# Problem     Array-05
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 01:43 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=list(map(int,input().split()))
total=0
for i in range(n):
    total+=l[i]
print(f"Mean:{total/n:.2f}")
