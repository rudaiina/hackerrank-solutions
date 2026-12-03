# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q22/problem?isFullScreen=true
# Problem     Count the even and odd values
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 10:36 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
m=int(input())
n=int(input())
sum_odd=0
sum_even=0
if m>1 and n>1 and m<100 and n<100:
    for i in range(m,n+1):
        if i%2==0:
            sum_even+=i
        else:
            sum_odd+=i
    print(f"The Even Sum value is {sum_even:.2f}\nThe Odd Sum value is {sum_odd:.2f}")
else:
    print("Invalid Input")
