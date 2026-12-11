info={
    "name":"Aastha",
    "age":19,
    "eligible":True
}
study={
    "college":"KIIT",
    "year":"3rd",
    "branch":"cse",
}
print("Info :",info)
info.update({"age":20})
print("Info (Age updated) :",info)
info.update({"DOB":"05-01-2007"})
print("Info (DOB updated) :",info)
info.update(study)
print("Info (Dict Study) :",info)
info.pop("DOB")
print("Info (DOB removed) :",info)
info.popitem()
print("Info (Last item in dict removed) :",info)
info.clear()
print("Info (Dict cleared) :",info)
print("Study :",study)
del study["branch"]     #deletes only 1 key
print("Study (Deleted key BRANCH) :",study)
#del study
print("Study :",study)  #throws error