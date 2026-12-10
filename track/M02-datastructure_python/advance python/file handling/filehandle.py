
# 1. Reading student.txt
file = open("c:/Users/SRISTI ROY/KodNest-Python/track/M02-datastructure_python/advance python/file handling/student.txt", "r")

print(file.readlines())
file.close()


# 2. Writing to Employee.text
f = open("c:/Users/SRISTI ROY/KodNest-Python/track/M02-datastructure_python/advance python/file handling/Employee.text", "w")

f.write("Welcome to python\n")
f.write("Welcomejavathon\n")
f.write("Thank You")

f.close()

print("Employee.text file written successfully!")


# 3. Appending content to student.txt
file1 = open("c:/Users/SRISTI ROY/KodNest-Python/track/M02-datastructure_python/advance python/file handling/student.txt", "a")

file1.write("\nThank you")
file1.close()


# 4. Reading and writing using r+
with open("c:/Users/SRISTI ROY/KodNest-Python/track/M02-datastructure_python/advance python/file handling/newfile.txt", "r+") as rwf:
    data = rwf.read()
    print(data)

    rwf.write("\nPython program")

    rwf.seek(0)
    print(rwf.read())
