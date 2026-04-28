'''class MyClass:
    x=5
#print(MyClass) 
fstclass = MyClass
print(fstclass)
print(fstclass.x)


class MyClass:
    def __init__(self,x,y):
       self.x = x
       self.y = y
fstclass1 = MyClass(10,5)
print("x =",fstclass1.x,"y=",fstclass1.y)
fstclass1.x = 20
print("x =",fstclass1.x,"y =",fstclass1.y)

fstclass2 = MyClass(1,2)
print("x =",fstclass2.x,"y=",fstclass2.y)
fstclass2.x = 40
print("x =",fstclass2.x,"y =",fstclass2.y)


class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def __str__(self):
    return f"The name is {self.name}. {self.name}'s age is {self.age}. "

p1 = Person("John", 36)
print(p1)

ej = Person("Fayaz",29)
print(ej)

class Student:
  def __init__(self, name, grades):
    self.name = name
    self.grades = grades #grades should be a list.

#  def __str__(self):
#    return f"The student's name is {self.name}. The student's grades are {self.grades}. "
  def avg(self):
    return sum(self.grades)/len(self.grades)

  def __str__(self):
    return f"The average is = {sum(self.grades)/len(self.grades)}"
    
s1 = Student("John", [100,90,80])
print(s1.name,s1,"The average for his grades = ",  s1.avg())
#print(s1)

import math
class Solution:
    __privateCounter = 0
 
    def sum(self):
        self.__privateCounter += 1
        print(self.__privateCounter)
        print(math.pi)
 
count = Solution()
count.sum()
count.sum()
# Here it will show error because it unable to access private member
#print(count.__privateCount)
print(count._Solution__privateCounter)
'''

import mymodule
mymodule.greeting("Shadha")
mymodule.greeting1("John")
import mymodule as m1

m1.greeting1("Rebekah")







