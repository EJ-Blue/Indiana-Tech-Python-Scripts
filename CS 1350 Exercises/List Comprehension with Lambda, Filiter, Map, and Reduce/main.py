 '''#Q1 List comprehension
x = int(input("What's your starting number? "))
y = int(input("What's your ending number? "))
s = int(input("How many steps do you wanna take? (Whole numbers only) "))
while x >= y and s >= 0:
    x = int(input("Make start number positive "))
    y = int(input("Make end number positive "))
    s = int(input("Make steps positive "))
rangelist = [item for item in range(x,y,s)]
print(rangelist)

#Q1 Lambda Family 
x = int(input("What's your starting number? "))
y = int(input("What's your ending number? "))
s = int(input("How many steps do you wanna take? (Whole numbers only) "))
while x >= y and s >= 0:
    x = int(input("Make start number positive "))
    y = int(input("Make end number positive "))
    s = int(input("Make steps positive "))
rangelist2 = list(map(lambda item: item, range(x,y,s)))
print(rangelist2)'''

'''#Q2 list comprehension
lst1 = [2,4,6,8,10,12,14]
lst2 = [item**2 for item in lst1 if item ** 2 >= 50]
print(lst2)


#Q2 Lambda family
lst1 = [2,4,6,8,10,12,14]
lst2 = list(map(lambda x: x**2, filter(lambda x: x**2 >= 50, lst1)))
print(lst2)'''

'''#Q3 List comprehension
cars = {"Sedan":1500, "SUV":2000, "Pickup":2500, "Minivan":1600, "Van":2400, "Semi":13600, "Bicycle":7, "Motorcycle":110}
lst = [item.upper() for item in cars if cars[item] < 5000 ]
print (lst) '''

#Q3 Lambda Family Tutoring version
'''cars = {"Sedan":1500, "SUV":2000, "Pickup":2500, "Minivan":1600, "Van":2400, "Semi":13600, "Bicycle":7, "Motorcycle":110}
carnum = list(cars.values())
print(carnum)
lst = list(filter(lambda x: x < 5000, carnum))
print (lst)
cars_flipped = {value: key for key, value in cars.items()} #This is dictionary comprehension
print(cars_flipped)
required_cars =  [ cars_flipped[item].upper() for item in lst ]
print(required_cars)'''
'''#Q3 Lambda Family in class version
cars = {"Sedan":1500, "SUV":2000, "Pickup":2500, "Minivan":1600, "Van":2400, "Semi":13600, "Bicycle":7, "Motorcycle":110}
lst = list(map(lambda item:item.upper(), filter(lambda item:cars[item] < 5000, cars)))
print(lst)'''

'''#Q4 Original
transposed_matrix = []
matrix = [[1,2,3,4],[4,5,6,8]]
for i in range(len(matrix[0])):
    transposed_row = []
    for row in matrix:
        transposed_row.append(row[i])
    transposed_matrix.append(transposed_row)
print(transposed_matrix)

#Q4 List comprehened version
matrix = [[1,2,3,4],[4,5,6,8]]
transposed_matrix = [[row[i] for row in matrix] for i in range(len(matrix[0]))]
print(transposed_matrix)'''

#Q4 Lambda Family 
matrix = [[1, 2, 3, 4], [4, 5, 6, 8]]
transposed_matrix = list(map(lambda *row: list(row), *matrix))
print(transposed_matrix)


