#Q1:
grade_book = {}
gsum = 0
count = 0
for n in range(int(input("How many students are there?"))):
    student_name = str(input("\nWhat is student's name? "))
    grade_book[student_name] = float(input("What's their grade? "))
print(grade_book)
'''for name, grade in grade_book.items():
    if grade >= 70:
        print(f"{name} passed with a grade of {grade}.")
    gsum += grade
    count += 1
print(f"The sum of all grades is {gsum} and the average is {gsum/count}.")

#Q2:
highest_grade = 0 
highest_student = ''

grade_book = {'Susan':[99,85,99],
    'Eduardo':[83,95,79],
    'Azizi':[91,100,82],
    'Pantipa':[97,91,92]
}
#Q2A
for student_name,grade in grade_book.items():
    grade_book[student_name] = sorted(grade)
print(grade_book) 
print()
#Q2B
for student_name,grade in grade_book.items():
    high_grade = max(grade)
    if high_grade > highest_grade:
        highest_grade = high_grade
        highest_student = student_name

print(grade_book)        
print(highest_student,":",highest_grade)
'''









