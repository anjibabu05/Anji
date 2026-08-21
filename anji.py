# #write an algorithm to find the smallest number in a list
# def find_smallest(numbers):
#     if not numbers:
#         return None
    
#     smallest = numbers[0]
#     for num in numbers:
#         if num < smallest:
#             smallest = num  
            
#     return smallest

# my_list = [34, 12, 89, 5, 23]
# print(find_smallest(my_list))




# #implement linear search for a target

# def linear_search(arr, target):
#     for index in range(len(arr)):
#         if arr[index] == target:
#             return index 
            
#     return -1
# numbers = [10, 50, 30, 70, 80, 20, 90, 40]
# target_value = 30

# result = linear_search(numbers, target_value)

# if result != -1:
#     print(f"target found at index: {result}")
# else:
#     print("target not found in the list")
    
    
    
    
# stack = []

# stack.append(10)  #push
# stack.append(20) 
# stack.append(30) 

# print(stack)

# item = stack.pop()  #pop
# print(item)
# print(stack)




# #Queue

# queue = []

# queue.append("asha")
# queue.append("ravi")
# queue.append("meera")

# person = queue.pop(0)

# print(person)
# print(queue)


#write a program to find leap year
year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")
    
    
    
# #program for simple calculator using input statement
# operator = input("Enter an operator (+, -, *, /): ")

# num1 = float(input("Enter the first number: "))
# num2 = float(input("Enter the second number: "))

# if operator == '+':
#     result = num1 + num2
#     print(f"Result: {num1} + {num2} = {result}")

# elif operator == '-':
#     result = num1 - num2
#     print(f"Result: {num1} - {num2} = {result}")

# elif operator == '*':
#     result = num1 * n2
#     print(f"Result: {num1} * {num2} = {result}")

# elif operator == '/':
#     if num2 == 0:
#         print("Error: Division by zero is not allowed.")
#     else:
#         result = num1 / num2
#         print(f"Result: {num1} / {num2} = {result}")

# else:
#     print("Invalid operator! Please run the program again and choose +, -, *, or /.")
    
    
# #write a program to swap 2 values without using temp variable
# a = 5
# b = 10

# print(f"Before swap: a = {a}, b = {b}")

# a, b = b, a

# print(f"After swap: a = {a}, b = {b}")


#write a program to find the second largest number in a list without using built-in functions max() or sorted  
def find_second_largest(numbers):
    if len(numbers) < 2:
        return "List must contain at least two elements."

    largest = float('-inf')
    second_largest = float('-inf')

    for num in numbers:
        if num > largest:
            second_largest = largest
            largest = num
        elif num > second_largest and num != largest:
            second_largest = num

    if second_largest == float('-inf'):
        return "There is no unique second largest number (all elements might be equal)."
    
    return second_largest

sample_list = [10, 20, 4, 45, 99]
result = find_second_largest(sample_list)

print(f"The second largest number is: {result}")




17 aug
year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")
    
    
x = 20
y = 50

print(f"before swap: x = {x}, y = {y}")
x, y = y, x
print(f"after swap: x = {x}, y = {y}")


n = 5
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()



def find_second_largest(numbers):
    if len(numbers) < 2:
        return "List must contain at least two elements."

    largest = float('-inf')
    second_largest = float('-inf')

    for num in numbers:
        if num > largest:
            second_largest = largest
            largest = num
        elif num > second_largest and num != largest:
            second_largest = num

    if second_largest == float('-inf'):
        return "There is no unique second largest number (all elements might be equal)."
    
    return second_largest

sample_list = [10, 20, 4, 45, 99]
result = find_second_largest(sample_list)

print(f"The second largest number is: {result}")
    
    
def count_character_frequency(input_string):
    frequency_dict = {}
    
    for char in input_string:
        if char in frequency_dict:
            frequency_dict[char] += 1
        else:
            frequency_dict[char] = 1
            
    return frequency_dict

text = "pawan kalyan"
result = count_character_frequency(text)

print("Character Frequencies:")
print(result)

    
class Calculator:

    def add(self, num1: float, num2: float) -> float:
        return num1 + num2

    def subtract(self, num1: float, num2: float) -> float:
        return num1 - num2

    def multiply(self, num1: float, num2: float) -> float:
        return num1 * num2

    def divide(self, num1: float, num2: float) -> float | str:
        if num2 == 0:
            return "Error: Division by zero is not allowed."
        return num1 / num2


calc = Calculator()

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(f"Addition ({a} + {b}): {calc.add(a, b)}")
print(f"Subtraction ({a} - {b}): {calc.subtract(a, b)}")
print(f"Multiplication ({a} * {b}): {calc.multiply(a, b)}")
print(f"Division ({a} / {b}): {calc.divide(a, b)}")

print(f"Division by Zero ({a} / 0): {calc.divide(a, 0)}")