
"""
Recursion Functions

1) privet
2) privet n times
3) Sum 0+1+2+3+4+5
4) Factorial 5! = 1*2*3*4*5 = 120
5) Fibonacci 0,1,1,2,3,4,8,13,21,34,55
"""


def privet(x):
    if x == 0:
        return
    else:
        print('Hello, World!')
        privet(x-1)

privet(4)

print("-----------------------")

def sum(x):
    if x == 0:
        return 0
    elif x == 1:
        return 1
    else:
        return x + sum(x-1)

z = sum(5)
print(z)

print('-----------------------')

def factorial(x):
    if x == 0:
        return 1
    else:
        return x * factorial(x-1)
print(factorial(5))

print('-----------------------')

def fibonacci(x):
    if x ==0:
        return 0
    elif x == 1:
        return 1
    else:
        return fibonacci(x-1)+fibonacci(x-2)

print(fibonacci(10))




