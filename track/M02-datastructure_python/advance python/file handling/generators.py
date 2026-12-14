#Normal Function
def numbers():
    return [10, 20, 30]
res = numbers()
print(res)

#Generatorm (large data) - yield(remember the previously executed value)
def numbers():
    print("First yield is excuted")
    yield 10
    print("Second yield is excuted")
    yield 20
    print("Third yield is excuted")
    yield 30

res = numbers()
print(res)
print(next(res)) #10
print(next(res)) #20
print(next(res)) #30
#print(next(res)) #stop Iteratiion

for value in res:
    print(value)

#Using for range in Generator function (1-)

def count_numbers():
    for i in range(1, 6):
        yield i
    for num in count_numbers():
        print(num)

#access 1000000 value
#normal func (101 memory is allocated once)
numbers = [i for i in range(1000000)]
print(numbers[0])

#Generator func
nums = (i for i in range(1000000))
print(next(nums))
print(next(nums))

#Read jobs one at a time using Generator
def get_job_titles(jobs):
    for job in jobs:
        yield job["title"]
jobs = [
    {"title": "Python Developer"},
    {"title": "Java Developer"},
    {"title": "Data Analyst"},
    {"title": "Frontend Developer"}
]
for title in get_job_titles(jobs):
    print(title)

