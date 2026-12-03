# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q26/problem?isFullScreen=true
# Problem     Automorphic or Not
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 11:20 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
if n>=1 and n<=9:
    x='Not '
    if n==(n**2)%10:
        x=''
    print(f'The Number {n:.1f} is {x}Automorphic Number')
else:
    print('Invalid Input')
