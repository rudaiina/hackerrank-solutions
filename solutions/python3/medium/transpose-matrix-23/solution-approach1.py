# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/transpose-matrix-23/problem?isFullScreen=true
# Problem     Transpose Matrix 23
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 02:45 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=[]
for i in range(n):
    x=[]
    for j in range(n):
        x.append(int(input()))
    l.append(x)
print("Array elements are:")
for i in range(n):
    for j in range(n):
        print(l[i][j],end=' ')
    print()
print("Transpose matrix is:")
for i in range(n):
    for j in range(n):
        print(l[j][i],end=' ')
    print()
