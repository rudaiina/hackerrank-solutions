# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/divisible-by-specified-number/problem?isFullScreen=true
# Problem     Divisible-by-specified-number
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 01:49 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=list(map(int,input().split()))
k=int(input())
count,total=0,0
print(f"The elements that are divisible by {k} is",end=' ')
for i in l:
    if i%k==0:
        print(i,end=' ')
        count+=1
        total+=i
print(f"\nThe Count of the value that is divisible by {k} is {count}\nThe Sum of value that is divisible by {k} is {total}")
