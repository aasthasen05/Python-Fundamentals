#vote eligibility
a=int(input("Enter your age : "))
if(a>=18):
    print("You can vote")
elif(a>=65):
    print("You must not drive")
else:
    print("You cannot vote")

#even or odd number
num=int(input("Enter number : "))
if(num<0):
    print("Enter positive number.")
elif(num>0):
    if(num%2==0):
        print(num,"is an even number.")
    else:
        print(num,"is an odd number.")
elif(num==0):
    print("Enter number greater than 0")
else:
    print("Enter valid number")