# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q21/problem?isFullScreen=true
# Problem     Sum of Range
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 10:30 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
m=int(input())
n=int(input())
sum=0
for i in range(m,n+1):
    sum+=i
print(f"The sum of Range value from {m} to {n} is {sum:.1f}")
