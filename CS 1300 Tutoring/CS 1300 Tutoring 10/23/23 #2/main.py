lst = []
sumeven = 0
counteven = 0
sumodd = 0
countodd = 0
sumall = 0 
countall = 0
avg_even = 0
avg_odd = 0
avg_all = 0
x  = int(input("Enter a number bigger than 0: "))
for i in range(x):
    item = int(input("Item = "))
    lst += [item]
for j in lst: #iterating in the list
    if j % 2 == 0: #checking if item is even
        counteven += 1 # counting the even number
        sumeven += j #updating the even number
    else:
        countodd += 1 
        sumodd += j 
sumall = sumeven + sumodd
avg_all = sumall/len(lst)

avg_odd = sumodd/countodd

avg_even = sumeven/counteven

print("The average of all numbers = ", avg_all)
print("The average of all even numbers = ", avg_even)
print("The average of all odd numbers = ", avg_odd)
