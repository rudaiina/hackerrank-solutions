# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/neon-number-9-2/problem?isFullScreen=true
# Problem     NEON-NUMBER
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 12:11 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
if n>=1 and n<=9:
    if n==((n**2)//10)+((n**2)%10):
        print(f"{n:03d} is a Neon Number.")
    else:
        print(f"{n:04d} is not a Neon Number.")
else:
    print("Invalid Input")
