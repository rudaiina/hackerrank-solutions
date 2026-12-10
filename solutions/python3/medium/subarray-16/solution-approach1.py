# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/subarray-16/problem?isFullScreen=true
# Problem     Subarray 16
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 04:27 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
l=list(map(int,input().split()))
k=int(input())
for i in range(0,len(l)-k+1):
    m=0
    for j in range(i,i+k):
        if m<l[j]:
            m=l[j]
    print(m,end=' ')
