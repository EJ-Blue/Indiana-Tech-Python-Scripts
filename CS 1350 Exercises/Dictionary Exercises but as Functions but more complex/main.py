import sys
student_Dict = {}

def create_dictionary():
    '''student_Dict[1]= "Shadha"'''
    for n in range(int(input("How many students are there?"))):
      student_name = str(input("\nWhat is student "+str(n+1)+"'s name? "))
      student_Dict[student_name] = float(input("What's their grade? "))
    print("create dictionary function")

def passing_Student_name():
    for name, grade in student_Dict.items():
        if grade >= 70:
            print(f"{name} passed with a grade of {grade}.")
    print("passing student names function")

def find_average_passing_avrage_Student_name():
    gsum = 0 
    count = 0
    for name, grade in student_Dict.items():
        gsum += grade 
        count += 1
    print(f"The sum of all grades is {gsum} and the average is {gsum/count}.")
    print("find_average_passing_avrage_Student_name")

def menu():
    while True:
        print("1-create dictionary ")
        print("2-Display all the passing student names")
        print("3-find_average_passing_avrage_Student_name")
        print("4-Exit")
        option = int(input("Please enter your option number from the above menu = "))
        if option == 1 :
            create_dictionary()
        elif option == 2:
            passing_Student_name()
        elif option == 3:
            find_average_passing_avrage_Student_name()
        else:
            sys.exit()
menu()





