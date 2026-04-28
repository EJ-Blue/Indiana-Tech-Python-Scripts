''''lst = [[1,2,3,4],[5,6,7,8]]
for i in range(len(lst)):
    print(lst[i])
    
lst = [[1,2,3,4],[5,6,7,8]]
for i in range(len(lst)):
    for j in range(len(lst[i])):
        print(lst[i][j],end = ' ')
    print()
for row in lst:    
    for item in row:        
        print(item, end=' ')    
    print()    
#print the items when i < j
for i in range(len(lst)):
    for j in range(len(lst[i])):
        if i < j:
            print(lst[i][j],end = ' ')
print()
lst[1][1] = 100
for row in lst:    
    for item in row:        
        print(item, end=' ')    
    print()'''    

#read data items from the user    
lst = []
for i in range(2):
    towDL = []
    for j in range(2):
        item = int(input("item: "))
        towDL += [item]
    print(towDL)
    lst += [towDL]
print(lst)


