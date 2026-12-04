# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-01-1-3/problem?isFullScreen=true
# Problem     Pattern-01
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-04, 11:58 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
for i in range(1,n+1):
    ch=65
    for j in range(1,2*n):
        if j<=n-i or j>=n+i and j<2*n:
            print(' ',end='')
        else:
            
            if j==n-i+1 or j==n+i-1:
                print(1,end='')
            else:
                print(chr(ch),end='')
                ch+=1
    print()
