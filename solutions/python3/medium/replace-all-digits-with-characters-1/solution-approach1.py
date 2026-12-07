# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/replace-all-digits-with-characters-1/problem?isFullScreen=true
# Problem     Replace All Digits with Characters 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 11:56 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
s=input()
for i in range(len(s)):
    if i%2==1:
        print(chr(ord(s[i-1])+int(s[i])),end='')
    else:
        print(s[i],end='')
        
