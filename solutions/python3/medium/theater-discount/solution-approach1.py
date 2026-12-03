# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/theater-discount/problem?isFullScreen=true
# Problem     Theater Discount
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 03:39 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n= int(input())
ref=input()
cou=input()
cls=input()
if 5<=n<=40:
    if cls=='k':
        cost=n*75
        if cou=='y':
            cost-=cost*2/100
        if ref=='y':
            cost+=50*n
        print(f"Ticket cost:{cost:.2f}")
    elif cls=='q':
        cost=n*150
        if cou=='y':
            cost-=cost*2/100
        if ref=='y':
            cost+=50*n
        print(f"Ticket cost:{cost:.2f}")
    else:
        print("Invalid Input")
else:
    print("Minimum of 5 and Maximum of 40 tickets")
        
