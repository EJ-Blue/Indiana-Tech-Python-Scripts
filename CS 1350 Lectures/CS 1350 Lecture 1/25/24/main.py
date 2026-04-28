l = [0,100,1,11,4,2,6,9]
print(max(l))
print(sorted(l))
print(sorted(l,reverse=True))

#level One Function
def print_welcome():
    print("Welcome CII Students")
    print("Welcome CII Students")
    print("Welcome CII Students")
print_welcome()
#level Two Function
def print_list_items(lst):
    for item in lst:
        print(item)
#level Three Function
def find_summation_list(lst):
    sumlist = 0
    for item in lst:
        sumlist +=item
    return sumlist
#level Four Function
def find_avg_list(lst):
    sumlst=find_summation_list(lst)
    avg= sumlst/len(lst)
    return sumlst, avg
lst=[3,41,0,9,2]
print_list_items(lst)
sumlst, average = find_avg_list(lst)
print(f"The summation of the list = {sumlist} The average of the list = {average}")