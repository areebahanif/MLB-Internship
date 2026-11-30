
file = open("students.txt", "r")

lines = file.readlines()

count = len(lines)

file.close()

print("Total number of lines:", count)
