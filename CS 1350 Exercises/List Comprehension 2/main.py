'''#Q1
x = int(input("What's your starting number? "))
y = int(input("What's your ending number? "))
s = int(input("How many steps do you wanna take? (Whole numbers only) "))

rangelist = [item for item in range(x,y,s)]
print(rangelist)'''

'''#Q2
lst1 = [2,4,6,8,10,12,14]
lst2 = [item**2 for item in lst1 if item ** 2 > 50]
print(lst2)'''

'''#Q3
cars = {"Sedan":1500, "SUV":2000, "Pickup":2500, "Minivan":1600, "Van":2400, "Semi":13600, "Bicycle":7, "Motorcycle":110}
lst = [item.upper() for item in cars if cars[item] < 5000 ]
print (lst)'''

'''#Q4
#Original
transposed_matrix = []
matrix = [[1,2,3,4],[4,5,6,8]]
for i in range(len(matrix[0])):
    transposed_row = []
    for row in matrix:
        transposed_row.append(row[i])
    transposed_matrix.append(transposed_row)
print(transposed_matrix)

#List comprehened version
matrix = [[1,2,3,4],[4,5,6,8]]
transposed_matrix = [[row[i] for row in matrix] for i in range(len(matrix[0]))]
print(transposed_matrix)'''





