# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/digital-wallet-balance-1/problem?isFullScreen=true
# Problem     Digital Wallet Balance 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 04:22 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
a,b,c,d=map(int,input().split())
print(f"Total Transactions: {b+c+d}\nRemaining Balance: {a-(b+c+d)}")
