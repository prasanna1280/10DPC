Profile = {"Name" : "Prasanna",
           "Age" : 46,
           "City" : "Bangalore"
           }

Profile["Age"] = 47
Profile["Skill"] = "AI"
Profile["Age"] -= 1

print(Profile)

Training = {"Day1" : "Python",
            "Day2" : "AI",
            "Day3" : "ML"
            }
Training["Day4"] = "DL"
Training["Day5"] = "NLP"
print(Training)

Project = {"Project1" : "AI-Claude",
           "Project2" : "AI-ChatGPT"
           }
Project["Project3"] = "AI-Bard"

merged = Profile | Training | Project
print(merged)