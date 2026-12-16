name = "Harry"
b = 'Harry'
m = '''Haryyy'''
#SLICING

s = name[0:3]
print(s)

print(name[2])
print(name[-1])

#same result denge 
print(name[-4:-1])
print(name[1:4])

##
print(name[:4]) #same as [0:4]
print(name[1:])# till length == [1:5]
print(name[1:5])

#slicing with skip value 

f = "123456789"
print(f[1:8:3])
# first 1:8 - 2345678 ==2 {234}5=== 25

b = "abcdefghijklmnopqrstuvwxyz"
print(b[1:9:4])
# 1-9== bcdefghi --bf
