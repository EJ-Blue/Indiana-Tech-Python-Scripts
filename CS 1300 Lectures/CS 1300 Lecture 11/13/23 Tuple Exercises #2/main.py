tpl = (25,3,10,9,31,20)
counteven = 0
sumeven = 0
sumindex = 0
for i in tpl:
    if i % 2 == 0:
        counteven += 1
        sumeven += i
print("The average of all even numbers is", sumeven/counteven)

#print(tpl[1::2])
for i in tpl[1::2]:
    sumindex += i
print("The sum of all numbers with odd indices is", sumindex)
#tpl[2] = 20

