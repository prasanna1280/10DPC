

task = ["wake up","run","eat","work","sleep"]
print(task)

task.append("play")
print(task)
'''
for i in task:
    if i == "eat":
        print("I am eating")
        task.remove("eat")
    else:
        print(i)
        task.remove(i)
'''
task.reverse()
print(task)