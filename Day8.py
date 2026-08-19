##Functions

def add(a,b):
    return a+b

print(add(20,50))
print(add(240,44034))

def sub(a,b):
    return a-b

print(sub(20,10))
print(sub(3409, 234))
print(sub(90,230))

def mul(a,b):
    return a*b

print(mul(20,10))
print(mul(3409, 234))

def div(a,b):
    return a/b

print(div(20,10))   
print(div(3409, 234))

def mod(a,b):
    return a%b

print(mod(20,10))
print(mod(3409, 234))

def power(a,b):
    return a**b

print(power(20,2))
print(power(3409, 3))

def floor_div(a,b):
    return a//b

print(floor_div(20,10))
print(floor_div(3409, 234))

def square(a):
    return a*a

print(square(20))   

def cube(a):
    return a*a*a

print(cube(20))

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

print(factorial(5))

def fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    else:
        fib_series = [0, 1]
        for i in range(2, n):
            next_number = fib_series[i-1] + fib_series[i-2]
            fib_series.append(next_number)
        return fib_series

print(fibonacci(10))

def greet(name):
    return f"Hello, {name}!"

print(greet("Alice"))