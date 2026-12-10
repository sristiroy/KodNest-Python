
file = open("c:/Users/SRISTI ROY/KodNest-Python/track/M02-datastructure_python/advance python/file handling/student.txt", "r")

#content = file.read()
#print(content)
print(file.readlines())
file.close()

f = open("Employee.text", "w")
f.write("Welcome to python\n")
f.write("Welcomejavathon\n")
f.write("Thank You")
f.close()

file1 = open("student.txt", "a")
file1.write("\nThank you")
file1.close()

'''with open("newfile.txt", "r+") as rwf:
    data = rwf.read()
    print(data)
    rwf.write("Python program")
    print(rwf.read())'''