name : U Anji babu
usn : KUB25EEE653
Date : 21/08/2026
#find even number and store it in new list
list = [10,3,5,6,7,8,9,24,3,5,6,7,89]
even_numbers = []

for num in list:
    if num % 2 == 0:
        even_numbers.append(num)

print("Even numbers:", even_numbers)



#consider a string "university" and reverse it without using ::=1
string = "university"
reverse = ""

for char in string:
    reverse = char + reverse

print(reverse)



#find the average of the list of element
numbers = [10, 3, 5, 6, 7, 8, 9, 24, 3, 5, 6, 7, 89]

total = 0

for num in numbers:
    total = total + num

average = total / len(numbers)

print("Average =", average)


#find the smallest numbers
list = [-1, 3, 34, -8, -9, 1]

smallest = list[0]

for num in list:
    if num < smallest:
        smallest = num

print("Smallest number =", smallest)



#find common elements in 3 lists
list1 = [1,2,3,4]
list2 = [3,4,5,6]
list3 = [4,5,6,7]

common = []

for x in list1:
    if x in list2 and x in list3:
        common.append(x)

print("common elements:", common)


#print the number not divisible by 3
list = [3,10,12,54,75,89,25,23]
for num in list:
    if num % 3 != 0:
        print(num)
        
        
        
#consider a string "university" and count the characters
string = "university"
print(len(string))


#find the second smallest elements
list = [10, 3, 5, 6, 7, 8, 9, 24, 3, 5, 6, 7, 89]

second_smallest = sorted(set(list))
print(second_smallest[1])


#swap only the first and last elements
list = [-1,3,34,-8,-9,1]
list[0], list[-1] = list[-1], list[0]

print(list)


#find repeating values in both the list
list1 = [1,2,3,4]
list2 = [3,4,5,6]
result = [x for x in list1 if x in list2]

print(result)


#print the numbers divisible by 3 and 5
list = [3,10,15,54,75,89,25,23]
result = []

for num in list:
    if num % 3 == 0 and num % 5 == 0:
        result.append(num)

print(result)


#find the smallest and largest elements 
list = [10,3,5,6,7,8,9,24,3,5,6,7,89] 

smallest = min(list)
largest = max(list)

print("Smallest:", smallest)
print("Largest:", largest)


#swap only first and third elements 
list = [-1,3,34,-8,-9,1]

list[0], list[2] = list[2], list[0]

print(list)


#find non-repeating values in both the list
list1 = [1,2,3,4]
list2 = [3,4,5,6]


result = [x for x in list1 + list2 if (list1 + list2).count(x) == 1]

print(result)


#take the number as input and square it if it is divisible by 3
num = int(input("Enter a number: "))

if num % 3 == 0:
    print(num ** 2)