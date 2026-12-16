friends = ["Harry","7","False","34.4"]
#lists are mutable 
friends.append("Sani")
print(friends)
print(friends[0])
friends[2] = "True"
print(friends)
print(friends[2])

#strings me new string aati thi on apply functions but here  it will change  the original string 
l1= [2,3,6,32,67,21,34]
l1.sort()
print(l1)
l1.reverse()
print(l1)
l1.insert(3,8)#This will add 8 at 3 index
print(l1)
l1.append(69)
print(l1)
value = l1.pop(2)
print(value)
l1.pop(2)#Will delete element at index 2 and return its value.
print(l1)
l1.remove(21)#will remove 21 from the list
print(l1)
#after applying every function the original list changes 
