numbers = [1,5,4,8,7,6,2,5]

numbers.append(9)
numbers.insert(1,2)
numbers.extend([4,5,6,6,10])
numbers.remove(6)
print(numbers.pop())
print(numbers.index(6))
print("count of 6 is : ",numbers.count(6))
numbers.sort()
numbers.reverse()
numbers.clear()
print(numbers)

new_list = numbers.copy()

new_list.append(100) # this is deep copy 
print(numbers)
print(new_list)

