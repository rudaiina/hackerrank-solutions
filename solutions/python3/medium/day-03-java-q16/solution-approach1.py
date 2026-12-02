# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q16/problem?isFullScreen=true
# Problem     Vowels or Consonants
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 03:49 p.m.
# ──────────────────────────────────────────────────

a=input()
if a.lower() in ['a','e','i','o','u']:
    print(f"The Character {a} is Vowel")
elif a.lower()>='a' and a.lower()<='z':
    print(f"The Character {a} is Consonant")
else:
    print("Invalid Input")
