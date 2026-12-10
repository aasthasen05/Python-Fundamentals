'''NOTE :- String when printed as in set may not have order'''
s1={1,2,3}
s2={2,3,4}
print("S1 :",s1)
print("S2 :",s2)
print("Union of S1 and S2 :",s1.union(s2))
print("Intersection of S1 and S2 :",s1.intersection(s2))
print("Symmetric Difference of S1 and S2 :",s1.symmetric_difference(s2))
print("Difference between S1 and S2 :",s1.difference(s2))
print("Are S1 and S2 disjoint set? :",s1.isdisjoint(s2))
print("Is S1 super set of S2? :",s1.issuperset(s2))
print("Is S1 sub set of S2? :",s1.issubset(s2))
print("\n")
# print("S1 update with S2 values & S2 : ")
# s1.update(s2)
# print("Union update : ",s1,s2)
# print("S1 update with S2 values & S2 : ")
# s1.intersection_update(s2)
# print("Intersection update : ",s1,s2)
# print("S1 update with S2 values & S2 : ")
# s1.symmetric_difference_update(s2)
# print("Symmetric difference update : ",s1,s2)
# print("S1 update with S2 values & S2 : ")
# s1.difference_update(s2)
# print("Symmetric difference update : ",s1,s2)
# print("\n")

print(__doc__)
print("\n")
a={"hello","world"}
print("Set A :",a)
b={"hehe","good","morning"}
print("Set B :",b)
print("\n")
a.add("hi")
print("Set A (added hi) :",a)
a.update(b)
print("Set A (updated with b) :",a)
a.remove("hi")
print("Set A (removed hi) :",a)
a.discard("hi")
print("Set A (discarded hi) :",a)

#discard()/remove() does same thing, when not present in set discard doesnt give error but remove gives error
item=a.pop()
print("Set A (after pop):",a)
print("Popped item :",item) #we dont know which item will be popped as sets are unordered

a.clear()       #clear the set a
print(a)        #prints empty set

del a           #set deleted
# print(a)      #gives an error