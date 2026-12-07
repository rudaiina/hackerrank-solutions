# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/count-the-number-of-vowels-2-1/problem?isFullScreen=true
# Problem     Count the Number of Vowels 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 02:16 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
s=input()
count=0
for i in s:
    if i.lower() in ['a','e','i','o','u']:
        count+=1
print(count)
