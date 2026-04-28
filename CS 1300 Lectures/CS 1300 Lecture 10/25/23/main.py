lst = []
countall = 0 
sumall = 0
countneg = 0 
sumneg = 0
countTwo = 0
countEven = 0
sumEven = 0
countOdd = 0
sumOdd = 0
n = int (input("Enter a number = "))
if n == 0:
    print("Please make it bigger than 0")
else:
    for i in range(n):
        item = int(input("Item = "))
        lst += [item]
    for j in lst:
        if j < 0:
            sumneg += j
            countneg += 1
        if j == 2:
            countTwo += 1
        if j % 2 == 0:
            sumEven += j 
            countEven += 1 
        else:
            sumOdd += j 
            countOdd += 1
        countall += 1 
        sumall += j
print("The averge of all number is",sumall/len(lst))
if countTwo > 0:
    print("There are ",countTwo,"2's.")
else:
    print("There are no 2's.")
if countneg > 0:
    print("The average of the negative numbers is",sumneg/countneg)
else:
    print("No negatives here")
if countEven > 0:
    print("The average of all even numbers is", sumEven/countEven)
else:
    ("No evens here")
if countOdd > 0:
    print("The average of all odd numbers is", sumOdd/countOdd)
else:
    ("No odd here") 