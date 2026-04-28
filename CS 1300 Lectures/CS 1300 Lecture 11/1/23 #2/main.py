'''numbers = [ 3, 7, 11, 13, 17, 19]
print(numbers)
print(numbers[0:len(numbers):1]) 
print(numbers[:len(numbers):1])
print(numbers[:len(numbers):])
print(numbers[::]) 
print(numbers[:]) 
print("display the items in the even indices ",numbers[::2]) # display the items in the even indices
for i in range(0,len(numbers),2):
    print(numbers[i],end=' , ')
print()
for i in range(len(numbers)):
    if i %2 == 0:
        print(numbers[i],end=' , ')
print()
print("display the items in the odd indices",numbers[1::2]) # display the items in the odd indices 
for i in range(1,len(numbers),2):
    print(numbers[i],end=' , ')
print()
for i in range(len(numbers)):
    if i %2 != 0:
        print(numbers[i],end=' , ')
print()
print("display the items in the odd indices",numbers[1::3])

print(numbers[:3]) #3 is the stop index
print(numbers[3:6:]) # starting from index 3 to 6( index 6 will not be included)
print(numbers[::-1]) # display the reverse for the list "numbers"
print(numbers[9:]) # that will generate empty list
print(len(numbers))
print(numbers[5:len(numbers)])
print(id(numbers))
numbers[:] = [] # empty the content of the list or delete the items from the list not delete the list
print(numbers)
print(id(numbers))
numbers = [] # delet the old list and create a new list called numbers
print(numbers)
print(id(numbers))


#modify the data items 
lst1 = [1,2,3,4,5,6,7,8,9,10]
print(lst1)
lst1[4:9]=[0,0,0,0,0]#modify the data items to zeroes starting from index 4 to index 9
print(lst1)
lst1 = [1,2,3,4,5,6,7,8,9,10]
lst1[4:9]=[0,0,0,0,0,0,0,0]
print(lst1)
lst1 = [1,2,3,4,5,6,7,8,9,10]
lst1[4:9]=[0]
print(lst1)'''
numbers = [ 3, 7, 11, 13, 17, 19] 
print(numbers[-1:2:-1])
print(numbers[-1:-4:-1]) 
print(numbers[-2:-4:-1]) 
print(numbers[-2:-4:-2])


