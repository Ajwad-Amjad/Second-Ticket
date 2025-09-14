import os

if os.path.exists("grades.txt"):
    with open("grades.txt","r",encoding="utf-8")as file:
        data = file.read()
        print(data)
else:
    print("grades.txt not found")
