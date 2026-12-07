# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/character-replace-1/problem?isFullScreen=true
# Problem     Character replace 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 02:01 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
s=input()
ch1=input()
ch2=input()
for i in s:
    if i==ch1:
        print(ch2,end='')
    elif i==ch2:
        print(ch1,end='')
    else:
        print(i,end='')
        
