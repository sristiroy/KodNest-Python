def find_duplicates(numbers):
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            if i != j and numbers[i] == numbers[j]:
                return True
            return False
numbers = [10, 23, 35, 10,  22, 45] 
result = find_duplicates(numbers)      
if result:
    print("Duplicate found")
else:
    print("Duplicate not found")