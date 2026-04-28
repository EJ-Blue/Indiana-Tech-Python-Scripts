#ver 1 use in if statement
n1 = int(input("Enter number: "))
n2 = int(input("Enter number: "))
n3 = int(input("Enter number: "))
if n1 >= n2:
    if n1 >= n3:
        print(n1,"is max")
if n2 >= n1:
    if n2 >= n3:
        print(n2,"is max")
if n3 >= n1:
    if n3 >= n2:
        print(n3,"is max")