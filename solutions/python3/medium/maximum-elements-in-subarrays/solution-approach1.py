# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/maximum-elements-in-subarrays/problem?isFullScreen=true
# Problem     Maximum elements in Subarrays
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 12:30 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
lst=list(map(int,input().split()))
k=int(input())
for i in range(0,n-k+1):
    m=0
    for j in range(i,i+k):
        if m<lst[j]:
            m=lst[j]
    print(m,end=' ')
