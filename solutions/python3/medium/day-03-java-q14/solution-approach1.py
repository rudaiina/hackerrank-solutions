# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q14/problem?isFullScreen=true
# Problem     Character Type
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 01:49 p.m.
# ──────────────────────────────────────────────────

n=input()
if n>='A' and n<='Z':
    x='Upper Case'
elif n>='a' and n<='z':
    x='Lower Case'
elif n>='0' and n<='9':
    x='Number'
else:
    x='Symbol'
print(f"The Given Character {n} is {x}...")
