#methods
a=" HeLlO!!!! Hello!!!! HELLO!!!! "
# string are immutable (unmodifiable)
print(a.upper())
print(a.lower())
print(a.strip()) #strips any blanks spaces before and after
print(a.rstrip("!")) #strips only trailing characters
print(a.replace("HeLlO","Hi"))
print(a.split(" "))
hd="introduction to Python"
print(hd.capitalize())

#padding
hw="Hello World"
print(hw.center(50)) #total length of string is 50 after centering it including padding and string itself
print(hw.center(50,"."))  #'.' is the padding character
padding=hw.center(50,"!")
print("Total dots used for padding the above sentence is :",padding.count("!"))

#boolean
x="hi"
y="who!!!"
print("x :",x)
print("y :",y)
print("Does x ends with \'!!!\'? :",x.endswith("!!!"))
print("Does y ends with \'!!!\'? :",y.endswith("!!!"))
print("Does x starts with \'h\'? :",x.startswith("h"))
print("Does y starts with \'h\'? :",y.startswith("h"))

str1="Welcome to console"
print(str1)
print("Does the string ends with \'to\' if we check between 4-10th character? :",str1.endswith("to",4,10))
print("String (to) found at postion using find method:",str1.find("to")) #finds 1st occurence (8 not 9) and gives -1 if not found
print("String (to) found at postion using index method:",str1.index("to")) #finds 1st occurence (8 not 9) and gives error if not found
print("Is it alphanumerical string? :",str1.isalnum())
print("Is it alphabetical string? :",str1.isalpha())

str2="Welcometoconsole"
print(str2)
print("Is it alphanumerical string? :",str2.isalnum())
print("Is it alphabetical string? :",str2.isalpha())
print("Is it lowercase string? :",str2.islower())
print("Is it uppercase string? :",str2.isupper())
print("Is it numeric string? :",str2.isnumeric())

str3="123456789"
print(str3)
print("Is it alphanumerical string? :",str3.isalnum())
print("Is it alphabetical string? :",str3.isalpha())
print("Is it lowercase string? :",str3.islower())
print("Is it uppercase string? :",str3.isupper())
print("Is it numeric string? :",str3.isnumeric())
print("Is it printable string? :",str3.isprintable())

str4="12345\t6789" #'\n' is the non-printable character in this string
print(str4)
print("Is it printable string? :",str4.isprintable())
print("Is it white spaces string? :",str4.isspace())

str5="     " 
print(str5)
print("Is it printable string? :",str5.isprintable())
print("Is it white spaces string? :",str5.isspace()) #'true' only if string contains only white spaces

str6="Hello World"
print(str6)
print("Is every word capitalized in this string? :",str6.istitle())

str7="Hello world"
print(str7)
print("Is every word capitalized in this string? :",str7.istitle())
print("Every word capitalized :",str7.title())
print(str7.swapcase()) #swaps uppercase to lowercase and vice versa
