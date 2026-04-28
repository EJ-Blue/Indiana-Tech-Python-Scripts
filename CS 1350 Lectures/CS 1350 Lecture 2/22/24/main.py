'''
class MyClass:
    x = 5

print(MyClass)

fstclass = MyClass
print(fstclass)
print(fstclass.x)
'''

class MyClass:
    def __init__(self,x,y):
        self.x = x 
        self.y = y
fstclass1 = MyClass(10,5)
print(fstclass1)
print("x =",fstclass1.x,"y=",fstclass1.y)
fstclass1.x = 20
print("x =",fstclass1.x,"y =",fstclass1.y)
fstclass2 = MyClass(1,2)
print("x =",fstclass2.x,"y=",fstclass2.y)
fstclass2.x = 40
print("x =",fstclass2.x,"y =",fstclass2.y)



