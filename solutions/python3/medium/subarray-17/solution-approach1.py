# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/subarray-17/problem?isFullScreen=true
# Problem     Subarray 17
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 04:30 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=list(map(int,input().split()))
k=int(input())
count=0
for i in range(n):
    s=l[i]
    for j in range(i+1,n):
        if s<k:
            s+=l[j]
    if s==k:
        count+=1
print(count)
