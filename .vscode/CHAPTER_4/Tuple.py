a = "Harry"
print(type(a))

b = ["4", "3", "Harry"]
print(type(b))

c = ("4", "3", "Harry")
print(type(c))

v = ()#empty tupple
print(type(v))
p = (1,)
print(type(p))

tuple =(1,4,5,3,True,"Harry")
# tuple[0] ="sani"
# print(tuple)#'tuple' object does not support item assignment

no = tuple.count(1)#no. of times 
print(no)

v = tuple.index("Harry")
print(v)