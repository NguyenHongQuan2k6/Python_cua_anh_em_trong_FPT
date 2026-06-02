'''
def factorial(n):
    if n==0:
        return 1
    return factorial(n-1)
'''
'''
def fibonacci(n):
    if n==0:
        return 0
    elif n==1 or n==2:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)

x=int(input())
for i in range(x+1):
    print(fibonacci(i))
'''
def power(x:float,n:int):
    if n==0:
        return 1
    elif n<0:
        return 1 / power(x,-n)
    return x * power(x,n-1)


print(power(2.2,2))