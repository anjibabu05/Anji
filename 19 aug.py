# create a list from 1 to 20 and count even numbers
# find the smallest number in the list
# take a number and dividor as the input and check if it is divisiable by the divisor
#reverse a list of numbers from 1 to 20
#take a number as input and check if it is prime.
#write a program to find positive numbers in list of integers 


numbers = list(range(1, 21))

even_count = 0

for num in numbers:
    if num % 2 == 0:
        even_count += 1

print("List: ", numbers)
print("Total number of even numbers:", even_count)







numbers = [24, 53,32, 67, 3, 98]

smallest = min(numbers)

print("The smallest number is:", smallest)





number = int(input("Enter the number: "))
divisor = int(input("Enter the divisor: "))

if number % divisor == 0:
    print("the number is divisible by the divisor")
else:
    print("the number is not divisible by the divisor")
    
    
    
    
    
    
numbers = list(range(1,21))

reverse_numbers = numbers[::-1]

print("original list: ", numbers)
print("reversed list: ", reverse_numbers)



list = [10, -5, 3, -1, 7, 0, -2, 8]
positive_numbers = []

for num in list:
    if num > 0:
        positive_numbers.append(num)

print("Positive numbers:", positive_numbers)



find the sum of positive numbers in the list
list = [100, -5, 32, -100, 750, 0, -2, 81]
sum_positive = 0
for num in list:
    if num > 0:
        sum_positive += num
        
print("sum of positive numbers: ", sum_positive)



list = [100, -5, 32, -100, 750, 0, -2, 81]

count = 0

for num in list:
    if num > 10:
        count += 1
        
print("count of numbers greater than 10: ",count)


list = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]

total = 0

for num in list:
    total += num
    
average = total / len(list)

print("Average: ", average)


list = [10, 15, 22, 31, 40, 47, 56, 63, 78, 85]

even = []
odd = []


for num in list:
    if num % 2 ==0:
        even.append(num)
    else:
        odd.append(num)
        
print("even numbers: ", even)
print("odd numbers: ", odd)





list = [10,23,33,40,58,67,72,81,90,100]
count = 0

for num in list:
    if num % 5 == 0:
        count += 1
        
print("count of numbers divisible by 5: ", count)


list = [10, -5, 3, -1, 7, 0, -2, 8]
index_value = list.index(0)

print("The index value of 0 is:", index_value)





list = [100, -5, 32, -100, 750, 0, -2, 81]

length = len(list)

print("The length of the list is:", length)



# create 2 list of 10 numbers each and add them together to create a new list

list1 = [5, 5, 5, 5, 5, 5, 5, 5, 5, 5]
list2 = [5, 15, 25, 35, 45, 55, 65, 75, 85, 95]

list3 = [x + y for x, y in zip(list1, list2)]

print("List 1:", list1)
print("List 2:", list2)
print("sum of 2 lists: ", list3)




#create a list of 10 elements and separate it as even numbers and create a new list with those even numbers




list = [10, 23, 33, 40, 58, 67, 72, 81, 90, 100]
print(list)
list[6] = 75
print(list)



