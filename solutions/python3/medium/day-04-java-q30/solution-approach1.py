# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q30/problem?isFullScreen=true
# Problem     Series-03
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 11:56 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
a,b=1,1
print(f"Number series from 1 to {n} is ",end='')
for i in range(1,n+1):
    if i%2==0:
        print(a*3,end=' ')
        a+=1
    else:
        print(b*2,end=' ')
        b+=1
