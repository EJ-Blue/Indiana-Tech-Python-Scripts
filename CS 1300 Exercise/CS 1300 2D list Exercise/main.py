sumodd = 0
countodd = 0
n=int(input(" n = "))
towDL =[]
for i in range(n):
    lst =[]
    for j in range(n):
       item = int(input(" item = "))
       lst=lst + [item]
    print(lst) 
    towDL=towDL+[lst]
'''for i in range(len(towDL)):
    print(towDL[i])
print()'''
for row in towDL:
    print(row)
print()
for i in range(len(towDL)):
    for j in range(len(towDL[i])):
        if i == j:
            print(towDL[i][j],end=' ')
print()

for i in range(n):
    for j in range(n):
        if towDL[i][j] % 2 == 1:
            sumodd += towDL[i][j]
            countodd += 1 
if countodd > 0:
    print(sumodd)
    print(sumodd/countodd)
else:
    print("No odds here")

