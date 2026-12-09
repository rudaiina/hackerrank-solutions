# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/replace-odd-even/problem?isFullScreen=true
# Problem     Replace-odd-even
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 01:56 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=list(map(int,input().split()))
print("Before Replacement of value 0 and 1:",end='')
for i in l:
    print(i,end=' ')
print()
print("After Replacement of value 0 and 1:",end='')
for i in l:
    print(i%2,end=' ')
