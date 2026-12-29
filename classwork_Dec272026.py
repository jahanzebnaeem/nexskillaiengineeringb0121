# # print(1+1)
# # print("Hello, World!")

# # # Variable Declaration
# # firstName = "Jahanzeb"
# # print(firstName)

# # Data Types
# age = 20  # Integer
# height = 5.9  # Float
# isStudent = True  # Boolean
# name = "Jahanzeb"  # String
# print(age)
# print(height)
# print(isStudent)
# print(name)

# # Naming Conventions
# # camelCase
# firstName = "Jahanzeb"
# print(firstName)

# # PascalCase
# FirstName = "Jahanzeb"
# print(FirstName)

# # snake_case
# first_name = "Jahanzeb"
# print(first_name)

# kebab-case (not valid in Python variable names)

# Commenting
# Shorcut for commenting code in VS Code: Ctrl + / 0r Ctrl + K + C
# Sortcut for uncommenting code in VS Code: Ctrl + / 0r Ctrl + K + U

# Conditional Statements
# If-Else Statement

print("Please enter your age:")
age = int(input())
# if age >= 18:
#     print("You are an adult.")
# else:
#     print("You are not an adult.")

# If-Elif-Else Statement
if age < 13:
    print("You are a child.")
elif age < 20:
    print("You are a teenager.")
else:
    print("You are an adult.")

# You have to create a grade calculator using if-elif-else statements. The program should take a score as input and print the corresponding grade based on the following criteria:
# Score >= 90: Grade A
# Score >= 80 and < 90: Grade B
# Score >= 70 and < 80: Grade C
# Score >= 60 and < 70: Grade D
# Score < 60: Grade F

# Switch Case (Python 3.10 and above)
match age:
    case age if age < 13:
        print("You are a child.")
    case age if age < 20:
        print("You are a teenager.")
    case _:
        print("You are an adult.")


# Create a grade calculator using match-case statements. The program should take a score as input and print the corresponding grade based on the following criteria:
# Score >= 90: Grade A
# Score >= 80 and < 90: Grade B
# Score >= 70 and < 80: Grade C
# Score >= 60 and < 70: Grade D
# Score < 60: Grade F
