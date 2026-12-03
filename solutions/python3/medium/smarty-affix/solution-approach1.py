# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/smarty-affix/problem?isFullScreen=true
# Problem     Smarty Affix
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 12:16 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
b=int(input())
for i in range(a,b+1):
    print(f"{i:0{len(str(b))}d}",end=' ')
