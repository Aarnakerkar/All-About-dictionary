student_data={"id1":"Zoey","id2":"Jiya","id3":"Zoey","id4":"Nirvana","id5":"Jiya"}
result={}
x=[]
for y,z in student_data.items():
    if z not in x:
        x.append(z)
        result[y]=z
for k,v in result.items():
    print(k,":",v)