marks =[70, 84, 98]
stu_marks = marks
print(marks)
print(stu_marks)

first =[1, 2, 3]
second = first
print(first is second)
print(first == second)




#Modification/mutation

num = [10, 20]
values = num
values.append(30)
print(num)
print(values)

#Reassignment

num = [10, 20]
values = num
values= [100, 200]
print(num)
print(values)