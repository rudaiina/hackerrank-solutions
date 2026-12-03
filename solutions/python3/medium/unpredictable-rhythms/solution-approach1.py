# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/unpredictable-rhythms/problem?isFullScreen=true
# Problem     Unpredictable Rhythms
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 12:25 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
a= int(input())
b= int(input())
if a>b:
    print("Provide valid input")
else:
    for i in range(a,b+1):
        for j in range(2,(i//2)+1):
            if i%j==0:
                x=0
                break
            x=1
        if x:
            print(i,end=' ')
