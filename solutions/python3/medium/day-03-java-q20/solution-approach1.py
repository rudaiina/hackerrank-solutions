# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q20/problem?isFullScreen=true
# Problem     Eligible for Placement
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 04:19 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
name=input()
arrear=int(input())
cgpa=int(input())
if arrear==1 and cgpa>70:
    x=''
elif arrear==2 and cgpa>75:
    x=''
else:
    x='Not '
print(f"Name of the Student:{name}\n{name} is {x}Eligible for Placement")
