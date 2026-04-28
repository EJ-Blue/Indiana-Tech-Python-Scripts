counteven = 0
sumeven = 0
countodd = 0
sumodd = 0
countall = 0
sumall = 0
n = int(input('Please enter how many numbers:'))
if n == 0:
    print("Please enter a positive number greater than 0")
else:
    for i in range (n):
        num = int(input('Please enter a number: '))
      
        if num % 2 == 0:
            counteven += 1 
            sumeven += num
        else:
            countodd += 1
            sumodd += num
        countall += 1 
        sumall += num
    if counteven > 0:
        print ('The average of the even numbers is', sumeven/counteven)
    else:
        print('No even numbers here')
    if countodd > 0:
        print ('The average of the odd numbers is', sumodd/countodd)
    else:
        print('No odd numbers here')
        
    print('The average of all numbers is', sumall/countall) 


    



