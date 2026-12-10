class Mynumber:
    def __init__(self):
        self.num = 2
    def __iter__(self):
        return self
    def __next__(self):
        if self.num <= 10:
                value = self.num
                self.num += 2

                return value
        
        raise StopIteration
n = Mynumber()
print(n)
print(next(n))
print(next(n))
print(next(n))
print(next(n))
print(next(n))

for value in n:
    print(value)