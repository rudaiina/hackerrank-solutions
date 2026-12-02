# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q17/problem?isFullScreen=true
# Problem     Arithmetic Calculation
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 03:57 p.m.
# ──────────────────────────────────────────────────

a=int(input())
b=int(input())
c=input()
if c=='+':
    print(f"Addition of two number is {(a+b):.1f}")
elif c=='-':
    print(f"Subtraction of two number is {(a-b):.1f}")
elif c=='*':
    print(f"Multiplication of two number is {(a*b):.1f}")
elif c=='/':
    print(f"Division of two number is {(a/b):.1f}")
elif c=='%':
    print(f"Modulo of two number is {(a%b):.1f}")
else:
    print("Invalid Input")
