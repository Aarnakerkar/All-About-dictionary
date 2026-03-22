dict={"name":"Nirvana","age":10,"age2":10,"age3":10,"gender":"female"}
print(dict)
k=10
r=0
for key in dict:
    if dict[key]==k:
        r=r+1
print(r)