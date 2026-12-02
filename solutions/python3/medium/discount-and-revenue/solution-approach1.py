# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/discount-and-revenue/problem?isFullScreen=true
# Problem     Discount and Revenue
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 04:35 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
price=int(input())
quantity=int(input())
revenue = price * quantity
discount=0
if revenue>5000:
    discount=f"{(revenue*10/100):.2f}"
    revenue-=float(discount)
print(f"The discount is Rs.{discount}\nThe net revenue is Rs.{revenue:.2f}")
