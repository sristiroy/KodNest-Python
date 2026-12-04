weekend = ("Saturday", "Sunday")
print(weekend)
technologies = ("Python", "SQL", "Git")
print(technologies[0])
print(technologies[-1])
print(technologies[-2])

ratings = (5, 4, 5 , 3, 5)
print(ratings)

empty_tuple = ()
print(empty_tuple)
print(len(empty_tuple))

#Single element Tuple
single_value =(7,)
not_a_tuple = (7)
print(type(single_value))
print(type(not_a_tuple))

point = 10, 20
print(point)
print(type(point))

Student_record = (101, "Sri", "Python", 86)
print("Complete Record:", Student_record)
print("Student ID:", Student_record[0])
print("Student Name:", Student_record[1])
print("Last value:", Student_record[-1])
print("Number of fields:", len(Student_record))


names = ("Srii", "Deblina", "Polu", "Priti", "Polu")
print(names.count("Polu"))
print(names.index("Polu"))
print(names[3])
print(names[-2])
yn = (names[0:3])
print(yn, type(yn))

#loop
for n in names:
    print(n)

# constructors
Student_info = (101, "Sri", "Python", 86)
print(Student_info, type(Student_info))



#unpacking tuple--> variable
fruits = ("apple", "banana", "cherry")
(f1, f2, f3) = fruits
print(f1)
print(f2)
print(f3)
#packing variable --> tuple
a = 10
b = 20
c = 30
nums = (a, b, c)
print(nums, type(nums))


a = (1, 2, 3)
b = (5, 6, 7, 8)
c = a+b
print(c , type(c))

