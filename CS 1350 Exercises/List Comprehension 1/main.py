#Q1
l = [-2, 0,-14,5,44,0]
listpost = [item for item in l if item > 0]
listneg = [item for item in l if item < 0]
listnotzero = [item for item in l if item != 0]
print(l, listpost, listneg, listnotzero)

#Q2
lst = [item for item in range(-5,6) if (item <= 0) and (item % 2 == 0)] 
print("list=",lst)
