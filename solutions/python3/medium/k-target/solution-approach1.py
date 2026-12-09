# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/k-target/problem?isFullScreen=true
# Problem     K Target
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 03:14 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n,k=map(int,input().split())
l=list(map(int,input().split()))
count=-1
for i in l:
    if i==k:
        count+=1
print(count)
