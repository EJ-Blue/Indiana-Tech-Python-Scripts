'''my_list = [1, 2, 3, 4, 5]
item_to_find = 3
index = -1

for i in range(len(my_list)):
    if my_list[i] == item_to_find:
        index = i
        break
 
if index != -1:
    print(f"The item {item_to_find} is found at index {index}.")
else:
    print(f"The item {item_to_find} does not exist in the list.")'''
lst = []
n = int(input("How many numbers?"))
for i in range(n):
    item = int(input("Item = "))
    lst += [item]

# Print a table header
print("Index Value")

# Iterate over the list and print in tabular form
for i in range(len(lst)):
    item = lst[i]
    double = item * 2
    print(i,":", " ", double)

