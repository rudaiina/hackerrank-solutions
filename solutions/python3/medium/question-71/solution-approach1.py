# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/question-71/problem?isFullScreen=true
# Problem     Fuel Consumption
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 03:53 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
b=int(input())
if a<0 or b<0:
    print("Invalid Input")
else:
    print(f"Liters/100KM\n{(a/b)*100:.2f}\nMiles/gallons\n{((b*0.6214)/(a*0.2642)):.2f}")
