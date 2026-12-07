# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/difference-of-the-character/problem?isFullScreen=true
# Problem     Difference of the character
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 01:56 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
s=input()
a,b=0,0
for i in s:
    if i=='*':
        a+=1
    else:
        b+=1
diff=abs(a-b)
x=3       
if diff%2==0:
    x=2
print(f"The Difference of the character in the given string: {diff:0{x}d}")
