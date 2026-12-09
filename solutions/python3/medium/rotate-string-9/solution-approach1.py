# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/rotate-string-9/problem?isFullScreen=true
# Problem     Rotate String 9
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:29 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
a=input()
b=input()
res="false"
n=len(a)
for i in range(n):
    b=b[1:]+b[0]
    if a==b:
        res='true'
        break
print(res)    
