def add_student1():    
    name = input("Enter name: ")
    age = input("Enter age: ")
    course = input("Enter course: ")
    with open("student1.txt", "a") as file:
        file.write(name + "," + age + "," + "\n")
    print("Student added successfully")
def display():
    try:
        with open("student.txt", "r") as file:
            data = file.read()
            print("\nStudent Record: ")
            print(data)
    except FileNotFoundError:
            print("File doesnot exist in the directory")
    except PermissionError:
            print("Permission denied")
    except Exception as e:
            print ("Error occured", e)
add_student1()
display()
   