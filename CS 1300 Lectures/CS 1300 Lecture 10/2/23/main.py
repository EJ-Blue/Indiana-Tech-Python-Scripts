'''seq1 = "E.J."
seq2 = [1,3,4,5,67,75]
seq3 = [1.1,2.3,4.5,5.5]
seq4 = ['s','a',36,'no']
for i in seq1:
    print(i,end="")
print()
print('why')
sumseq2 = 0
for i in seq2:
    sumseq2 += i
print(sumseq2)
print(sumseq2/5)'''

numlist = [10,1,2,66,100]
print(numlist)
sumlist = 0
counter = 0
while counter <= 4:
#while counter <= length(numlist):
    sumlist += numlist[counter]
    counter += 1
print(sumlist)
print(sumlist/counter) 


