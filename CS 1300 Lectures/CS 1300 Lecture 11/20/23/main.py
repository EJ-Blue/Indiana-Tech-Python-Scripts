a = [[77, 68, 86,73], [96,87,89,81], [70,90,86,81]]
print(a[0])
#This code will generate first data item from each list
for row in a:
    print(row[0])

#Even numbers from each list    
for row in a:
    for item in row:
        if item % 2 == 0:
            print(item,end=' ')
#Counts how many even number
counteven = 0
for row in a:
    for item in row:
        if item % 2 == 0:
            counteven += 1
print(counteven)

#Gets the Average of all even numbers
counteven = 0 
sumeven = 0 
for row in a:
    for item in row:
        if item % 2 == 0:
            counteven += 1
            sumeven += item
print(sumeven/counteven) 
#Numbers with even indexes
for row in a:    
    for item in row:        
        print(row[::2], end=' ')    
    print() 

'''b = [[[1, 'shadha'], 68, 86,73], [96,87,89,81], [70,90,86,81]]
print(b[0])
print(b[0][0])
print(b[0][0][1])
print(b[0][0][1][3])'''
