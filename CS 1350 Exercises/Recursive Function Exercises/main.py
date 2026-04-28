import sys

def powerFunc(x,n):
    for i in range():
        power = x ** n
    return power
    print("create dictionary function")
    
def FactorialFunc(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact
    print("passing student names function")

def fact_Rec(n):
    if n == 1:
        return 1
    else:
        return n * fact_Rec(n - 1)

def power_Rec(x,n):
    if n == 0:
        return 1 
    elif n == 1:
        return x 
    else:
        return x * power_Rec(x,n - 1)

def menu():
    while True:
        print("1-power function ")
        print("2-factorial function")
        print("3-recursive factorial function")
        print("4-recursive factorial function")
        print("5-Exit")
        option = int(input("Please enter your option number from the above menu = "))
        if option == 1 :
            powerFunc()
        elif option == 2:
            FactorialFunc()
        elif option == 3:
            fact_Rec()
        elif option == 4:
            power_Rec()
        else:
            sys.exit()
menu()
n = int(input("Input the value of n: "))



