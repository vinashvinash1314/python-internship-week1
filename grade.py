# Program 2: Student grade
marks = []
for i in range(1, 6):
    marks.append(float(input(f"Enter marks for subject {i} (out of 100): ")))

total = sum(marks)
percentage = total / 5

if min(marks) < 35:
    grade = "Fail"
elif percentage >= 80:
    grade = "A"
elif percentage >= 65:
    grade = "B"
elif percentage >= 50:
    grade = "C"
else:
    grade = "D"

print("Total:", total)
print("Percentage:", percentage)
print("Grade:", grade)
