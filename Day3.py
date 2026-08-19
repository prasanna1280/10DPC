#Conditional statements

score = int(input("Enter your Exam score: "))
if(score>100): 
    print("Invalid Exam score!!! - Please enter valid score mark.")
else:
    if(score >=90):
        print("Your grade is A")
    elif(score>=80):
        print("Your grade is B")
    elif(score>=70): 
        print("Your grade is C")
    elif(score>=60): 
        print("Your grade is D")
    else:
        print("Your grade is F")
        




##Nested Statements
age = int (input("Enter your age: "))

Pro = input("Enter your sub plan : ")

if(age>=18):
    if Pro:
        print("Full Access")
    else:
        print("Learn Mode")
else:
    print("Not Allowed")

##Ternary Conditions

Status = "Adult" if age>=18 else "Minor"
print(Status)
