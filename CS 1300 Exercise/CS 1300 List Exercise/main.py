'''# 1 
lst = []
countEven = 0
n = int(input("How many numbers?")) 
for i in range(n):
    item = int(input("Item = "))
    lst += [item]
for j in lst:
    if j % 2 == 0: 
        countEven += 1 
if countEven > 0:
    print("There are",countEven,"even numbers.")
else:
    print("No even numbers here!")

#2 
lst = []
countNeg = 0 
n = int(input("How many numbers?"))
for i in range(n):
    item = int(input("Item = "))
    lst += [item]
for j in lst:
    if j < 0:
        countNeg += 1 
if countNeg > 0:
    print("There are",countNeg,"negative numbers.")
else:
    print("No negative numbers here!")

#3
lst = []
lst2 = []
n = int(input("How many numbers?"))
for i in range(n):
    item = int(input("Item = "))
    lst += [item]
print(lst)
for j in lst:
        lst2 += [lst[n-1]]
        n -= 1 
print(lst2)

#4
lst = []
sumOdd = 0
n = int(input("How many numbers?"))
for i in range(n):
    item = int(input("Item = "))
    lst += [item]
for j in lst:
    if j % 2 != 0:
        sumOdd += j
if sumOdd > 0:
    print("Sum of odds =",sumOdd)
else:
    print("No odd numbers here!") 
    

#5
lst = []
lst2=[]
n = int(input("How many numbers?"))
for i in range(n):
    item = int(input("Item = "))
    lst += [item]
print(lst)
for j in lst:
    if j < 0:
        lst2 += [0]
    else:
        lst2 += [j]
print(lst2)

#6
lst = []
n = int(input("How many numbers?"))
for i in range(n):
    item = int(input("Item = "))
    lst += [item]
print(lst)
ask = int(input("What item are you searching for? "))
if ask in lst:   #the code ask in lst returns a Boolean.
    print("Here's your item", ask)
else:
    print('Too bad! So sad!')

#7
lst = []
position_list =[]
countFind = 0
n = int(input("How many numbers?"))
for i in range(n):
    item = int(input("Item = "))
    lst += [item]
print(lst)    
find = int(input("What item are you looking for? ")) 
for i in range(len(lst)):
    if lst[i] == find: 
        position_list += [i]
        countFind += 1
        #break
    elif lst[i] != find:
        pass

if countFind > 0: 
    print(position_list[0] , "is the index of the first time appearance of ", find , " in the list.")
else:
    print("Sorry! Your item is not here.")
print(lst)
print(position_list)    

#8
lst = []
countX = 0
n = int(input("How many numbers? ___"))
for i in range(n): 
    item = input("Item = ")
    lst += [item]        
for j in lst:
    if j == "x":
        countX += 1 
if countX > 0:
    if countX ==1:
        print(f"There is only {countX} x in the list.")
    else:
        print(f"There are {countX} x's",)
else:
    print("No x's here.")'''

#9
'''lst = []
n = int(input("How many numbers?"))
for i in range(n):
    item = int(input("Item = "))
    lst += [item]
print(lst)

templst = []
for item in lst:
    if item not in templst:
        templst += [item]
lst = templst
print(lst)'''

#10
'''lst = []
n = int(input("How many numbers?"))
for i in range(n):
    item = int(input("Item = "))
    lst += [item]

print("Index Value")

for i in range(len(lst)):
    item = lst[i]
    double = item * 2 
    print(i,":", " ", double)'''

#EXTRA

numbers = [ 3, 7, 11, 13, 17, 19]
print(numbers[-1:2:-1])
print(numbers[-1:-4:-1]) 
print(numbers[-2:-4:-1]) 
print(numbers[-2:-4:-2]) 














