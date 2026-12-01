student_marks = [
    [78, 85, 91],
    [72, 88, 80]
]
print(student_marks)

#dictionarycontaining list
student={
    "name":"Asha",
    "subject":["Python","SQL","Java"]
}
print(student)

#dictionary containing dictionaries
students={
    "name":"Sri",
    "marks":{
        "Python":89,
        "SQL":83,
        "Java":78
    }
}
print(students)

#List containing dictionaries
student_list = [
    {
        "name":"Sristi",
        "branch":"CSE"

    },
    {"name":"Asha"},
    {"branch":"ECE"}
]
print(student_list)

#Combining lists and dictionaries
Students_ = [
    {
        "name":"Asha",
        "marks":[78, 85, 90]
    },
    {
        "name":"Ravi",
        "marks":[72,88,80]
    }
]
print(Students_)