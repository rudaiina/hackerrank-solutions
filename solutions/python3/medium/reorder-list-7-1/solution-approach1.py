# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/reorder-list-7-1/problem?isFullScreen=true
# Problem     Reorder List 7
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 12:26 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l1=list(map(int,input().split()))
x=1
l2=[]
for i in range(n):
    if i%2==0:
        l2.append(l1[i//2])
    else:
        l2.append(l1[n-x])
        x+=1
print('Reorder List is:')
print(l2)
        
