student =[ 
    ("mike", {16, 88}),
    ("alice", {17, 89}),
    ("alex", {16, 80}),
    ("bob", {18, 90})
]
student.append(("lia", {17,98}))
student.remove(("mike", {16, 88}))
highest_grade = max(student, key=lambda s: s[0])
student_sorted = sorted(student,key=lambda s: s[0],reverse=True )
print(student_sorted)