from collections import defaultdict

students = defaultdict(lambda: "Not found")
students[101] = "Ali"
students[102] = "Sara"

print(students[1000])

