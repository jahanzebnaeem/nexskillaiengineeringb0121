# firstName = "Jahanzeb"
# print(firstName[:5])
# print(len(firstName))
# print(firstName[:1])
# firstName[1] = "z"  # This will give an error because strings are immutable in Python
# firstName = firstName[:1] + "z" + firstName[2:]  # This is how you can change a character in a string
# print(firstName)

my_list = [1, 2, 3, 4, 5]
# print(my_list)
print(my_list[1:4])  # prints [2, 3, 4]
print(my_list[::2])  # prints [1, 3, 5]

print(my_list)
my_list[0] = 10  # This will change the first element of the list to 10
print(my_list)  # prints [10, 2, 3, 4, 5]



