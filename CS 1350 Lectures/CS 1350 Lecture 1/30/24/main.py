'''#Level 1:
def print_lines():
    print ("Hi")
    print ("Hi")
    print ("Hi")
print_lines()'''

#Level 2 and Level 3
def print_list_items(lst):
    for item in lst:
        print(item)
def find_summation_list(lst):
    sumlist = 0
    for item in lst:
        sumlist += item
    avg = sumlist/len(lst)
    return sumlist, avg
lst=[3,41,0,9,2]
print_list_items(lst)    
sumlist,average = find_summation_list(lst)
print(sumlist, average)
