# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/difference-of-the-character/problem?isFullScreen=true
# Problem     Difference of the character
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 02:29 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
s=input()
diff=0
for i in s:
    if i=='*':
        diff+=1
    else:
        diff-=1
x=3       
if diff%2==0:
    x=2
print(f"The Difference of the character in the given string: {diff:0{x}d}")
