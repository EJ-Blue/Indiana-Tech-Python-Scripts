#Example 1 as Function
def calculate_grades():
    grade_book = {}
    gsum = 0
    count = 0
    for n in range(int(input("How many students are there? "))):
        student_name = str(input("\nWhat is student "+str(n+1)+"'s name? "))
        grade_book[student_name] = float(input("What's their grade? "))
    for name, grade in grade_book.items():
        if grade >= 70:
            print(f"{name} passed with a grade of {grade}.")
        gsum += grade
        count += 1
    print(f"The sum of all grades is {gsum} and the average is {gsum/count}.")
# Call the function to execute the code
calculate_grades()


#Example 2 as a function
def max_grades():
    highest_grade = 0 
    highest_student = ""
    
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
max_grades()




