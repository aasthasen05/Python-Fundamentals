marks=[3,5,7,"Hello",True,"-ve index"]
i=0
j=0
a=0
target=True
print(marks)
print(type(marks))
print(marks[0])
print(marks[1])
print(marks[2])
print(marks[3])
print(marks[4])

#negative indexing
print(marks[-1])
print(marks[len(marks)-1])
print(marks[0:5:2]) #first:last:jump

#find
print("DO you want to find\n1.integer\n2.string")
a=int(input("Enter option 1 or 2 : "))
if a==1 :
    i=int(input("Enter element to find in list : "))
else: 
    j=input("Enter element to find in list : ")

if j=="True":
    target=True
elif(j=="False"):
    target=False
else:
    target=j

found = False
for item in marks:
    if item == target and type(item) is type(target):
        found = True
        break

if found:
    print("Element found")
else:
    print("Not in list")

#making list
list=[i+1 for i in range(10)]
print("Numbers =",list)
list1=[i+1 for i in range(10) if i%2==0]
print("Odd numbers =",list1)
list1=[i+1 for i in range(10) if i%2!=0]
print("Even numbers =",list1)