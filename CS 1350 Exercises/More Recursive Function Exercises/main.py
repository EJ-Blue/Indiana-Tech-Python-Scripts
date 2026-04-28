'''#Q1
def multi_sentences(n):
    if n == 0:
        exit()
    else:
        print("Hello CSII Students")
        multi_sentences(n-1)
n = int(input("Input the value of n: "))
multi_sentences(n)    '''

#Q2 
def factorial(n):
    # Base case: factorial of 0 is 1
    if n == 0:
        return 1
    # Recursive case: n! = n * (n-1)!
    else:
        return n * factorial(n - 1)

# Test the function
n = int(input("Enter a non-negative integer: "))
if n < 0:
    print("Factorial is not defined for negative numbers.")
else:
    print(f"The factorial of {n} is {factorial(n)}.")

'''#Q3 - 1
def factorial(n):
    if n == 1:
        print(n)
    else:
        print(n)
        return(factorial(n-1))
n = int(input("Enter a non-negative integer: "))
factorial(n)

#Q3 - 2 
def factorial(m):
    if n == m:
        print(n)
    else:
        print(m)
        return (factorial(m+1))
n = int(input("Enter a non-negative integer: "))
factorial(1)      '''  
'''

#Q4
def multiply_recursive(n1, n2):
    # Base case: if either n1 or n2 is 0, return 0
    if n1 == 0 or n2 == 0:
        return 0
    # Base case: if n2 is 1, return n1
    elif n2 == 1:
        return n1
    # Recursive case: add n1 to the result of multiplying n1 by (n2 - 1)
    else:
        return n1 + multiply_recursive(n1, n2 - 1)

# Test the function
n1 = int(input("Enter the first non-negative integer: "))
n2 = int(input("Enter the second non-negative integer: "))

if n1 < 0 or n2 < 0:
    print("Please enter non-negative integers.")
else:
    result = multiply_recursive(n1, n2)
    print(f"The result of {n1} times {n2} is {result}.")


#Q5
def power(x, n):
    # Base case: if n is 0, return 1
    if n == 0:
        return 1
    # Base case: if n is 1, return x
    elif n == 1:
        return x
    else:
        return x * power(x, n - 1)

# Test the function
x = int(input("Enter the base (non-negative integer): "))
n = int(input("Enter the exponent (non-negative integer): "))

if x < 0 or n < 0:
    print("Please enter non-negative integers.")
else:
    result = power(x, n)
    print(f"The result of {x} raised to the power of {n} is {result}.")
    
#Q6
def sum_of_integers(n, m):
    # Base case: if n is greater than m, return 0
    if n > m:
        return 0
    # Base case: if n equals m, return n
    elif n == m:
        return n
    # Recursive case: return n plus the sum of integers from n+1 to m
    else:
        return n + sum_of_integers(n + 1, m)

# Test the function
n = int(input("Enter the first non-negative integer (n): "))
m = int(input("Enter the second non-negative integer (m): "))

if n < 0 or m < 0:
    print("Please enter non-negative integers.")
elif n > m:
    print("The first integer (n) should be less than or equal to the second integer (m).")
else:
    result = sum_of_integers(n, m)
    print(f"The sum of integers from {n} to {m} is {result}.")

#Q7
def fibonacci(n):
    # Base case: if n is 0, return 0
    if n == 0:
        return 0
    # Base case: if n is 1 or 2, return 1
    elif n == 1 or n == 2:
        return 1
    # Recursive case: compute the Fibonacci number recursively
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

# Test the function
n = int(input("Enter the number of terms for the Fibonacci series: "))

if n < 0:
    print("Please enter a non-negative integer.")
else:
    result = fibonacci(n)
    print(f"The result for the Fibonacci series up to {n} terms is {result}.")
'''

#Q8
def star(n):
    if n == 0:  # Base case: if n is 0, stop recursion
        return
    else:
        print('*' * n)  # Print n asterisks
        star(n - 1)  # Recursively call print_pattern with n-1

# Test the function
n = int(input("Input the value of n: "))
star(n)  # Start with n=5 for the given pattern


def Row(n):
    if n==1:
        print('*')
    else:
        print('*',end='')
        return(Row(n-1))
def Stars(s):
    if s==1:
        print('*')

'''
#Q9
def sum_of_elements(lst):
    if len(lst) == 0:
        return 0
    else:
        return lst[0] + sum_of_elements(lst[1:])

def sum_of_even_elements(lst):
    if len(lst) == 0:
        return 0
    else:
        if lst[0] % 2 == 0:
            return lst[0] + sum_of_even_elements(lst[1:])
        else:
            return sum_of_even_elements(lst[1:])

def sum_of_odd_index_elements(lst, index=0):
    if index >= len(lst):
        return 0
    else:
        if index % 2 == 1:
            return lst[index] + sum_of_odd_index_elements(lst, index + 1)
        else:
            return sum_of_odd_index_elements(lst, index + 1)

def maximum_element(lst):
    if len(lst) == 1:
        return lst[0]
    else:
        return max(lst[0], maximum_element(lst[1:]))

def length_of_list(lst):
    if len(lst) == 0:
        return 0
    else:
        return 1 + length_of_list(lst[1:])


# Test the functions
lst = [int(x) for x in input("Enter the list of integers separated by space: ").split()]

print("Sum of all elements:", sum_of_elements(lst))
print("Sum of all even elements:", sum_of_even_elements(lst))
print("Sum of all odd index elements:", sum_of_odd_index_elements(lst))
print("Maximum element in the list:", maximum_element(lst))
print("Length of the list:", length_of_list(lst))'''


'''def sum_of_elements(lst, n):
    if n == 0:
        return 0
    else:
        return lst[n - 1] + sum_of_elements(lst, n - 1)

def sum_of_even_elements(lst, n):
    if n == 0:
        return 0
    elif lst[n - 1] % 2 == 0:
        return lst[n - 1] + sum_of_even_elements(lst, n - 1)
    else:
        return sum_of_even_elements(lst, n - 1)

def sum_of_odd_index_elements(lst, n):
    if n <= 1:
        return 0
    elif n % 2 == 0:
        return lst[n - 1] + sum_of_odd_index_elements(lst, n - 2)
    else:
        return lst[n - 2] + sum_of_odd_index_elements(lst, n - 2)

def find_max_element(lst, n):
    if n == 1:
        return lst[0]
    else:
        max_rest = find_max_element(lst, n - 1)
        return max_rest if max_rest > lst[n - 1] else lst[n - 1]

def find_length(lst):
    if not lst:
        return 0
    else:
        return 1 + find_length(lst[1:])

# Test the functions
lst = list(map(int, input("Enter space-separated integers: ").split()))

print("Sum of all elements:", sum_of_elements(lst, len(lst)))
print("Sum of all even elements:", sum_of_even_elements(lst, len(lst)))
print("Sum of all odd index elements:", sum_of_odd_index_elements(lst, len(lst)))
print("Maximum element:", find_max_element(lst, len(lst)))
print("Length of the list:", find_length(lst))
'''


