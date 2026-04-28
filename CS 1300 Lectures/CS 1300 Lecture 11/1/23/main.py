numbers = [ 3, 7, 11, 13, 17, 19]


print(numbers[0:len(numbers):1])
print(numbers[:len(numbers):1])
print(numbers[:len(numbers):])
print(numbers[::])
print(numbers[:])
print(numbers[:len(numbers):])
''':
print(numbers[::2]) #display the item in the even indices
print(numbers[1::2]) #display the item in the odd indices
print(numbers[:3]) #3 is the stop index
print(numbers[3:6:]) #starting from index 3 to 6(index 6 not icluded)
print(numbers[::-1]) # Reverse
print(numbers[9:]) #empty list

print(len(numbers))
print(numbers[5:len(numbers)])
print(id(numbers)) 
numbers[:] = [] #empty the contents of the list or delete items from the list not delete the list
print(numbers)
print(id(numbers))
numbers = [] # delete the old list and make  a new list called numbers
print(numbers)
print(id(numbers))

#modify the data the items
lst1 = [1,2,3,4,5,6,7,8,9,10]
print(lst1)
lst1[4:9] = [0,0,0,0,0] #modify the items to zero from index 4 to 9 
print(lst1)
lst1[4:9] = [0,0,0,0,0,0,0,0]
print(lst1)
lst1[4:9] = [0]  
print(lst1)'''

