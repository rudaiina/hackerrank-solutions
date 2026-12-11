# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/next-smallest/problem?isFullScreen=true
# Problem     Next Smallest
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 03:56 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=list(map(int,input().split()))
for i in range(n):
    small=-1
    for j in range(i+1,n):
        if l[j]<l[i]:
            small=l[j]
            break
    print(small,end=' ')
    
