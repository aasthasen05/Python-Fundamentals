#sort in desc, index
list=[i+1 for i in range(10)]
print("Sorted list in ascending order=",list)
print("Index of 5 in list :",list.index(5))
list.sort(reverse=True)
print("Sorted list in descending order =",list)

#append,sort,reverse
list1=[4,8,5,2,9]
print("Unsorted new list :",list1)
list1.reverse()
print("Unsorted list reversed :",list1)
list1.append(1)
print("Appended 1 :",list1)
list1.sort()
print("Sorted list :",list1)

#occurence on an element
list2=[1,3,1,2,5,4,3,2,3]
print("Unsorted list :",list2)
print("No. of time(s) 3 occured in the list :",list2.count(3))

#references of list
list3=list2
list3[0]=0
print("Original list :",list2)
print("Copied list :",list3)
print("Original list too changes as Copied list doesn\'t copy, instead by assigning it gives a reference only.")
print("To copy we must use the copy operation on list.")

#copying list using list.copy(),insert,extend
list4=list3.copy()
list4[0]=1
print("Original list :",list3)
print("Copied list :",list4)
list4.insert(1,2)
print("After insertion new list :",list4)
list4.extend(list3)
print(list4) #changes list4
list5=list+list1+list2+list4
print("Concatenation of all the list in a new list :",list5)