my_list = [10, 20, 30, 40]
print("List:", my_list)


my_list = ["Python", "Java", "C++"]

print(my_list[0])
print(my_list[1])
print(my_list[-1])


my_list = [1, 2, 3]

my_list.append(4)
my_list.insert(1, 10)

print(my_list)


my_list = [10, 20, 30, 40]

my_list.remove(20)
my_list.pop()     # removes last
del my_list[0]    # deletes first

print(my_list)


my_list = ["Apple", "Banana", "Mango"]

for item in my_list:
    print(item)


numbers = [50, 10, 40, 20]

numbers.sort()
print("Sorted:", numbers)


my_list = [1, 2, 3, 4]

print(3 in my_list)
print(10 in my_list)


my_tuple = (10, 20, 30)
print("Tuple:", my_tuple)


colors = ("red", "green", "blue")

for c in colors:
    print(c)


my_tuple = (1, 2, 3)
# my_tuple[0] = 10  # This will cause TypeError


my_list = [10, 20, 30]
my_tuple = tuple(my_list)

print(my_tuple)


person = ("Gauri", 25, "Pune")

name, age, city = person

print(name)
print(age)
print(city)


numbers = (1, 2, 2, 3, 4)

print(numbers.count(2))  # occurrences of 2
print(numbers.index(3))  # position of 3


