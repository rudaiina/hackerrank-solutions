# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/seasons-1-1/problem?isFullScreen=true
# Problem     Seasons 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 11:23 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
_,n=input().split(':')
n=int(n)
if n in [3,4,5]:
    s='Spring'
elif n in [6,7,8]:
    s='Summer'
elif n in [9,10,11]:
    s='Autumn'
elif n in [12,1,2]:
    s='Winter'
else:
    s=''
if s=='':
    print('Invalid month')
else:
    print(f'Season:{s}')
