#geometric mean
def calcGmean(a,b):
    mean=(a*b)/(a+b)
    print("Geometric mean of",a,"and",b,"is",mean)

#comparison of number
def compareNum(a,b):
    if(a>b):
        print(a,"is greater than",b)
    elif(a==b):
        print(a,"and",b,"are equal")
    else:
        print(b,"is greater than",a)

#average
def avgNum(a=5,b=7):
    avg=(a+b)/2
    print("The average of",a,"and",b,"is",avg)

#exponential
def expNum(a,b=3):
    exp=a**b
    print(a,"to the power of",b,"is",exp)

#add
def add(*num):
    add=0
    for i in num:
        add=add+i
    print("Using print st. :- Addition :",add)
    return add

x=3
y=5
calcGmean(x,y)
compareNum(x,y)
avgNum() #default arg - values as taken in function
avgNum(b=4,a=2) #keyword arg - values are changed to use values other than the function ones
expNum(2) #required arg - value of either variable is given in func but other needs to put here otherwise error
a=add(1,3,6) #variable length arg - there can be multiple values given in form of tuple
print("Value of above addition is stored in a variable (a) using return st. = ",a)