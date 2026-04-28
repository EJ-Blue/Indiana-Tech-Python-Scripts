matrix = [[1,2,3,4],[4,5,6,8]]
transposed_matrix = [[row[i]**2  for row in matrix] for i in range(len(matrix[0]))]
print(transposed_matrix)

#Lambda Version
matrix = [[1,2,3,4],[4,5,6,8]]
transposed_matrix = list(map(lambda i:list(map(lambda row:row[i],matrix)),range(len((matrix[0])))))
print(transposed_matrix)

'''from functools import reduce
my_numbers = [4,6,9,23,5]'''



