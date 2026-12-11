# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/jewels-and-stones-15/problem?isFullScreen=true
# Problem     Jewels and stones 15
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 03:29 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
j=input()
stone=input()
count=0
jewel=''
for i in j:
    if i not in jewel:
        jewel+=i
for i in stone:
    if i in jewel:
        count+=1
print(count)
