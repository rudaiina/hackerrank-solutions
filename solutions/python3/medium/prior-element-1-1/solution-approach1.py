# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/prior-element-1-1/problem?isFullScreen=true
# Problem     Prior Element 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 04:33 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=list(map(int,input().split()))
count=0
for i in range(n):
    for j in range(i+1):
        if l[i]<l[j]:
            break
    else:
        count+=1
print(count)
