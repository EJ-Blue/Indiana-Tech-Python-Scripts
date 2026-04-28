def PowerFunc(x, n):
    # Function to calculate x raised to the power of n
    power = x ** n
    return power

def FactorialFunc(n):
    # Function to calculate the factorial of n
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

def FindY(n):
    # Function to find the value of Y
    y = 1
    sign = 1
    for i in range(1, n + 1):
        y += sign * (PowerFunc(3, i) / FactorialFunc(i))
        sign *= -1  # Toggle the sign for the next iteration
    return y

n = int(input("Input the value of n: "))
print("y =", FindY(n))


'''
def PowerFunc(x, n):
    power = x ** n
    return power

def FactorialFunc(n):
    if n == 0:
        return 1
    else:
        fact = 1
        for i in range(1, n + 1):
            fact *= i
        return fact

def FindY(n):
    y = 0
    sign = 1
    for i in range(n + 1):
        term = sign * PowerFunc(3, i) / FactorialFunc(i)
        y += term
        sign *= -1  # Toggle the sign for the next term
    return y

n = int(input("Input the value of n: "))
print("y =", FindY(n))
'''

