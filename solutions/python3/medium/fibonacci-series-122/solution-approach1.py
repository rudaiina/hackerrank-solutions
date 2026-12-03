# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/fibonacci-series-122/problem?isFullScreen=true
# Problem     Fibonacci series
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 03:23 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
b=int(input())
if a>=1 and b>=1 and a<=20 and b<=20:
    p,c,total=0,1,0
    for i in range(1,b+1):
        if a<=i:
            total+=p
        p,c=c,p+c
    print(f"The Sum of Fibonacci value is {(total):.1f}")
else:
    print("Invalid Input")
