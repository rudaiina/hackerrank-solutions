# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/collatz-sequence-6/problem?isFullScreen=true
# Problem     Collatz Sequence 6
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 12:36 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input('Enter a number\n'))
i=0
while True:
    print(n)
    if n==1:
        break
    if n%2==0:
        n=n//2
    else:
        n=(3*n)+1
    i+=1
print(f"count:{i}")
