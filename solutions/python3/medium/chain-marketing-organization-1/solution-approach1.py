# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/chain-marketing-organization-1/problem?isFullScreen=true
# Problem     Chain Marketing Organization 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 01:37 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
parent=input()
choice=input()
if choice=='Y':
    child=input().split(',')
    print(f"TOTAL MEMBERS:{1+len(child)}")
    print("COMISSION DETAILS")
    print(f"{parent}: {(500*len(child))} INR")
    for i in child:
        print(f"{i}: 250 INR")
else:
    print(f"Total Members: 1 \nComission Details\n{parent}: 250 INR")
