# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/same-or-not-4-1/problem?isFullScreen=true
# Problem     Same or Not 4
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 02:07 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
o,e=0,0
for i in range(n):
    x=int(input())
    if x%2==0:
        e+=1
    else:
        o+=1
if o==0:
    print("Even")
elif e==0:
    print("Odd")
else:
    print("Mixed")
