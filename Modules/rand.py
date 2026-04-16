import random

print(random.random())

print(random.randint(1, 10))

names = ["Ravi", "Anjali", "Kiran"]
print(random.choice(names))

nums = [1, 2, 3, 4]
random.shuffle(nums)
print(nums)


print(random.randrange(1, 10))