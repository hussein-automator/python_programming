n = int(input())

correct = 0
student = []
teacher = []

for i in range(n):
    student.append(input())
    
for i in range(n):    
    teacher.append(input())
    
    if student[i] == teacher[i]:
        correct += 1
print(correct)