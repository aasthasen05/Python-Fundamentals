#typecasting = conversion of one datatype to any other datatype
a="1"
b="2"
print(a+b) #answer is 12 (before typecasting)
print(int(a)+int(b)) #answer is now 3 (after typecasting-explicit)

#implicit typecasting
c=1.1   #higher datatype - float
d=2     #lower datatype - integer
print(c+d) #answer is 3.1 (float datatype) converted lower datatype into higher datatype