# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/semester-maximum-score/problem?isFullScreen=true
# Problem     Semester Maximum Score
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 10:44 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
sem=int(input())
sub=[]
for i in range(sem):
    sub.append(int(input()))
marks=[]
for i in range(len(sub)):
    l=[]
    for j in range(sub[i]):
        l.append(int(input()))
    marks.append(l)
print("Enter no of semester:")
print(sem)
for i in range(sem):
    print(f'Enter no of subjects in {i+1} semester:')
    print(sub[i])
max_marks=[]
x=0
for i in range(sem):
    print(f'Marks obtained in semester {i+1}:')
    m=0
    for j in range(sub[i]):
        print(marks[i][j])
        if marks[i][j]>100 or marks[i][j]<0:
            x=1
        if m<marks[i][j]:
            m=marks[i][j]
    max_marks.append(m)
if x==1:
    print('You have entered invalid mark.')
else:
    for i in range(sem):
        print(f'Maximum mark in {i+1} semester:{max_marks[i]}')
        
