# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/password-verification-2-2/problem?isFullScreen=true
# Problem     Password verification 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 12:29 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
a=input()
l,u=0,0
for i in a:
    if '0'<=a[0]<='9' or len(a)<4 or i==' ' or i=='/':
        v=0
        break
    v=1
    if 'a'<=i<='z':
        l=1
    if 'A'<=i<='Z':
        u=1       
if v!=0 and l!=0 and u!=0:
    print('Your Password is Valid')
else:
    print("Your Password is Invalid")
