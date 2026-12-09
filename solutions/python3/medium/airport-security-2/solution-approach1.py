# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/airport-security-2/problem?isFullScreen=true
# Problem     Airport Security 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 03:21 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=list(map(int,input().split()))
c0,c1,c2=0,0,0
for i in l:
    if i==0:
        c0+=1
    elif i==1:
        c1+=1
    else:
        c2+=1
print('0 '*c0+'1 '*c1+'2 '*c2)
