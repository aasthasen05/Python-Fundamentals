#how to modify a tuple
a=("hello","world","aastha")  #must end with comma if one element so python knows it is a tuple
print(type(a))
print("Original Tuple :",a)
temp=list(a)    #typecasting as tuple is immutable
temp.append("hi")   #add
temp.pop(0)         #remove
temp[1]="hehe"      #change
print("Modified tuple - using list :",temp)
a=tuple(temp)   #typecasting list to tuple
print("Modified tuple :",a)

#concatenation of tuple
b=("morning","afternoon","night")
c=a+b
print("Tuple A :",a)
print("Tuple B :",b)
print("Tuple C :",c)

k=(1,2,3,2,1,3,1,2,2,3)
print("Length of tuple :", len(k))
print("No. of time 2 occurs :",k.count(2))
print("Index of 3 :",k.index(3,0,3))      #searching 3 in sliced index 0 to 2 (written as 3 to know to end before 3)
print("Index of 2 :",k.index(2))