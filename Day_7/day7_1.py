letter="Hello, I am {} and I am from {}"
country="India"
name="Aastha"
print(letter.format(name,country))
print(letter.format(country,name))
txt="Price of 1kg apple is Rs.{price:.2f}"
print(txt.format(price=49.09999),"\n")


#f-string
f=f"We use f-string like this : Hello, I am {{name}} and I am from {{country}}"
st=f"Hello, I am {name} and I am from {country}"
print(st)               #no need to use format
print(f)
price=49.09999
txt=f"Price of 1kg apple is Rs.{price:.2f}"
print(txt)
int=f"2x3={2*3}"        #f-string
print(int)
print(type(int))