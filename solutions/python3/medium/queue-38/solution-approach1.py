# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/queue-38/problem?isFullScreen=true
# Problem     Queue 38
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:43 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
import math
n=int(input())
m=int(input())
a=list(map(int,input().split()))
total=0
for i in a:
    total+=i
print(math.ceil(total/m))
