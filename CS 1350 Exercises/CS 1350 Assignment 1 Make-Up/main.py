gradeDict = {}
n = int(input("How many students are there?"))
for i in range(n):
    student_name = str(input("What is student's name? "))
    gradeDict[student_name] = float(input("What's their grade? "))
print(gradeDict)

#Q1
gsum = sum(gradeDict.values())
avg = gsum/n 
print(f"The sum is {gsum}")
print(f"The average is {avg}") 
for name, grade in gradeDict.items():
    if grade > avg:
        print(f"{name}'s grade srupassed the average of {avg}") 

#Q2
list_of_grades = []
for grade in gradeDict.values():
    list_of_grades += [grade]
print(list_of_grades)

#Q3
def grades(list_of_grades, index = 0):
    if index < len(list_of_grades):
        if list_of_grades[index] > 70:
            print(list_of_grades[index])
        grades(list_of_grades, index + 1)
grades(list_of_grades)
