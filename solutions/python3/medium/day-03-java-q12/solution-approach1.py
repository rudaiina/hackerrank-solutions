# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q12/problem?isFullScreen=true
# Problem     Grading System
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 12:06 p.m.
# ──────────────────────────────────────────────────

name=input()
m1=int(input())
m2=int(input())
m3=int(input())
m4=int(input())
m5=int(input())
total=m1+m2+m3+m4+m5
avg=float(f"{(total/5):.1f}")
print(f"Name of the Student:{name}")
print(f"Total Mark:{total}")
print(f"Average Mark:{avg}")
if avg==100:
    grade='S'
elif avg>=90:
    grade='A'
elif avg>=80:
    grade='B'
elif avg>=70:
    grade='C'
elif avg>=60:
    grade='D'
elif avg>=50:
    grade='E'
else:
    grade="Fail"
print(f"Grade Mark:{grade}")
