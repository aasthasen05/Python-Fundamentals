#recursion
def factorial(n):
    if (n==0):
        return 1
    else:
        return (n*factorial(n-1)) 

def summation(n):
    if(n==0 or n==1):
        return n
    else:
        return (n+summation(n-1))

def fibonnaci(n):
    if(n==0 or n==1):
        return n
    else:
        return (fibonnaci(n-1)+fibonnaci(n-2))

n=int(input("Enter number : "))
print("Factorial of",n,"is",factorial(n))
print("Summation of",n,"is",summation(n))
print("Fibonnaci of",n,"is",fibonnaci(n))
print("Fibonnaci series of",n,":")
for i in range(n):
    print(fibonnaci(i))