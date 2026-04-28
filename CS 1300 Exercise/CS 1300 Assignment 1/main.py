#Ekene Onyekachi 
print('Question 1')
'''
x = 2
#y = 3
#Q1-A print('x = ', x)
#x = 2
#Q1-B print('Value of',x,'+',x,'is',(x+x))
#Value of 2 + 2 is 4
#Q1-C print('x =')
#x =
#Q1-D print((x+y),'=',(y+x))
#5 = 5'''

print('Question 2')
grade = float(input('Please input your grade: '))
if grade >= 90: 
    print('Congratulations! Your grade of',grade,'earns you an A in this course')

print('Question 3')
print(27.5 + 2)
print(27.5 - 2)
print(27.5 * 2)
print(27.5 / 2)
print(27.5 // 2)
print(27.5 ** 2)

print('Question 4')
radius = 2
pi = 3.14159
diameter = 2 * radius
circumference = 2 * pi * radius
area = pi * radius ** 2
print('The diameter of the circle is',diameter)
print('The circumference of the circle is',circumference)
print('The area of the circle is',area)

print('Question 5')
random = int(input('Please input a number: '))
if (random % 2) == 0:
    print("It's an even number")
if (random % 2) != 0:
    print("It's an odd number")

print('Question 6')
num1 = 1024
num2 = 2
if (num1 % 4) == 0:
    print("Yes! The number is a multiple of 4.")
if (num1 % 4) != 0:
    print("No! The number is not a multiple of 4.")
if (num2 % 10) == 0:
    print("Yes! The number is a multiple of 10")
if (num2 % 10) != 0:
    print("No! The number is not a multiple of 10")

print('Question 7')
num1 = 0 
square = num1 ** 2
cube = num1 ** 3 
print('number\tsquare\tcube')
print(num1,"\t",square,"\t",cube)

num1 = 1 
square = num1 ** 2
cube = num1 ** 3 
print(num1,"\t",square,"\t",cube)

num1 = 2
square = num1 ** 2
cube = num1 ** 3 
print(num1,"\t",square,"\t",cube)

num1 = 3
square = num1 ** 2
cube = num1 ** 3 
print(num1,"\t",square,"\t",cube)

num1 = 4 
square = num1 ** 2
cube = num1 ** 3 
print(num1,"\t",square,"\t",cube)

num1 = 5
square = num1 ** 2
cube = num1 ** 3 
print(num1,"\t",square,"\t",cube)

print('Question 8')
x = int(input('Please input a number: '))
y = int(input('Please input a number: '))
z = int(input('Please input a number: '))
maximum = max(x,y,z)
minimum = min(x,y,z)
print ('The sum of the 3 numbers is',x+y+z)
print ('The average of the 3 numbers is',(x+y+z)/3)
print ('The product of the 3 numbers is',x/y/z)
print ('The minimum of the 3 numbers is',minimum)
print ('The maximum of the 3 numbers is',maximum)

print('Question 9(EXTRA CREDIT)')
x = int(input('Please input a 5 digit number: '))
d1 = x//10000
d2 = (x-(d1*10000))//1000
d3 = (x-((x//1000)*1000))//100
d4 = (x-((x//100)*100))//10
d5 = (x-((x//10)*10))//1
print(d1,' ',d2,' ',d3,' ',d4,' ',d5,' ')

print('Question 10')
finalgrade = float(input('Please input your grade: '))
if 90 <= finalgrade <= 100:
    print("Your final grade is an A")
if 80 <= finalgrade <= 89:
    print("Your final grade is a B")
if 70 <= finalgrade <= 79:
    print("Your final grade is a C")
if 60 <= finalgrade <= 69:
    print("Your final grade is a D")
if finalgrade < 60:
    print("Your final grade is a F")


