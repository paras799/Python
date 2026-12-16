s = {1,2,5,6,4,5}

s.add(9)
# s.discard(5)
# print(s)
# print(hash("String"))
# print(s.pop())
# print(s.pop())
# print(s.pop())
# print(s.pop())
# s.clear()
# for i in s:
#     print(i)

s1 ={1,5,4,8,6,2}

# print("intersection is : ", s.intersection(s1))  # s|s1
# print("Union is : ", s.union(s1))                # s&s1
# print("Diffrence : ", s.difference(s1))          # s-s1
# print("Symetrix diff : ", s.symmetric_difference(s1)) #s^s1

print(s.symmetric_difference_update(s1))
print(s)