dict={
    "Aastha" : "Student",
    "Phone" : "Device"
}
print("Key Aastha = ",dict["Aastha"])

info={
    "name":"Aastha",
    "age":19,
    "eligible":True
}
print("Age =",info.get("age"))      #doesnt throw error if key doesnt exist     output=None
print("Age =",info["age"])          #throws error if key doesnt exist
print("Keys in dictionary info =",info.keys())
print("Values of dictionary info =",info.values())
print("Items of dictionary info =",info.items())
print("\n")

#iteration
print("Dictionary info (using for loop and info.keys()) :")
for key in info.keys():
    print(f"The value of {key} is {info[key]}")
print("\n")
print("Dictionary info (using for loop and info.items()) :")
for key,value in info.items():
    print(f"The value of {key} is {value}")