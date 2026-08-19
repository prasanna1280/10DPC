'''
for i in range(0,2):
    print(i)

list = ['a','b',1,2]
for i in list:
    print(i)   

d = {"name":"Prasanna", "Age" : 46 }
for i in d:
    print(d[i])
'''
keys = ['name','age','gender']
values = ['prasanna', 46, 'Male']

d = dict(zip(keys, values))
print(d)