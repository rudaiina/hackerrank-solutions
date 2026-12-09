# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/learning-digital-lock/problem?isFullScreen=true
# Problem     Learning Digital Lock
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 04:21 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
s=[]
while n!=0:
    s.append(n%2)
    n//=2
num=0
for i in range(len(s)):
    if s[i]==1:
        s[i]==0
    else:
        s[i]==1
        num+=2**i
        
print(num)

        
