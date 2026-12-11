# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/rotate-image-19/problem?isFullScreen=true
# Problem     Rotate Image 19
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 12:12 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=[]
for i in range(n):
    l.append(list(map(int,input().split())))
print('After Rotation')
for i in range(n):
    for j in range(n):
        print(l[n-j-1][i],end=' ')
    print()
