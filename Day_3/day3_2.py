fruit="mango"
a=len(fruit) #length of a string
print("Mango is a",a,"characters word")

#string slicing
name="Aastha Sen"
print(name)
print("Positive Slicing to get first name [0:6] :",name[0:6])       #include 0 but not 6
print("Positive Slicing to get last name [7:10] :",name[7:10])      #include 7 but to 10
print("Negative Slicing [:-4] :",name[:-4])                         #name[0:len(name)-4] works like this
print("Negative Slicing [-2:-4] :",name[-2:-4])                     #name[len(name)-2:len(name)-4] works like this
print("Negative Slicing [-4:-2] :",name[-4:-2])                     #name[len(name)-4:len(name)-2] works like this

