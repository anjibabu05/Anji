Name: U Anji babu
USN: KUB25EEE653

#print numbers divisible by 3,5,8 if none print none
numbers = [3, 10, 15, 54, 75, 25, 23]

found = False

for num in numbers:
    if num % 3 == 0 and num % 5 == 0 and num % 8 == 0:
        print(num)
        found = True

if not found:
    print("none")
    
    
    
#find the smallest and largest elements and swap them

numbers = [10, 3, 5, 6, 7, 8, 9, 24, 3, 5, 6, 7, 89]

smallest = min(numbers)
largest = max(numbers)

small_index = numbers.index(smallest)
large_index = numbers.index(largest)

numbers[small_index], numbers[large_index] = numbers[large_index], numbers[small_index]

print(numbers)

#replace -1 by 100
numbers = [-1, 3, 34, -8, -9, 1]

for i in range(len(numbers)):
    if numbers[i] == -1:
        numbers[i] = 100

print(numbers)

#find the average of 2 list
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]

total = sum(list1) + sum(list2)
count = len(list1) + len(list2)

average = total / count

print(average)

#take the number as input and add 5 it if it is divisible by 3
num = int(input("Enter a number: "))

if num % 3 == 0:
    num = num + 5

print(num)

#print number divisible by 3 but not 5
numbers = [3, 10, 15, 54, 75, 25, 23]

for num in numbers:
    if num % 3 == 0 and num % 5 != 0:
        print(num)
        
    
#find the elements greater than 20
numbers = [10, 3, 5, 6, 7, 8, 9, 24, 3, 5, 6, 7, 89]

for num in numbers:
    if num > 20:
        print(num)


#print only negative numbers
numbers = [-1, 3, 34, -8, -9, 1]

for num in numbers:
    if num < 0:
        print(num)
        
        
#find the count of list
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

count = (len(numbers))
print("Count: ", count)

#take the number as input and multiply 5 to it if it is divisible by 3
num = int(input("Enter a number: "))

if num % 3 == 0:
    print(num * 5)
    

#take 2 number as input from user and check whether the sum is divisible by 5(16)
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

sum = num1 + num2

if sum % 5 == 0:
    print("The sum is divisible by 5")
else:
    print("The sum is not divisible by 5")


#find prime numbers(17)
numbers = [10, 3, 5, 6, 7, 8, 9, 24, 3, 5, 6, 7, 89]

for num in numbers:
    if num > 1:
        for i in range(2, num):
            if num % i == 0:
                break
        else:
            print(num)
            


#perform list operations
numbers = [-1, 3, 34, -8, -9, 1]
numbers = [-1, 3, 34, -8, -9, 1]

print("List:", numbers)


print("Length:", len(numbers))


print("biggest number:", max(numbers))


print("smallest number:", min(numbers))


print("Sum of all numbers:", sum(numbers))


print("Ascending:", sorted(numbers))
print("Descending:", sorted(numbers, reverse=True))


numbers.append(10)
print("After append:", numbers)


numbers.remove(34)
print("After remove:", numbers)

numbers.reverse()
print("After reverse:", numbers)


#find the average of list
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

average = sum(numbers) / len(numbers)

print("Average =", average)


#take the divisors from 1 to 10 and check 1578693 is divisible or not if divisible create a list of divisors that divide it
num = 1578693
divisors = []

for i in range(1, 11):
    if num % i == 0:
        divisors.append(i)

print("Divisors:", divisors)



#take 2 number as input from user and if it divisible by 5 square the number
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a % 5 == 0:
    print("Square of", a, "is", a ** 2)
else:
    print("the number is not divisible by 5")
if b % 5 == 0:
    print("Square of", b, "is", b ** 2)
else:
    print("the number is not divisible by 5")

    
    
#find prime numbers and even numbers and odd numbers
numbers = [10, 3, 5, 6, 7, 8, 9, 24, 3, 5, 6, 7, 89]

prime = []
even = []
odd = []

for num in numbers:

    if num % 2 == 0:
        even.append(num)

    else:
        odd.append(num)

    if num > 1:
        is_prime = True

        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            prime.append(num)

print("Prime numbers:", prime)
print("Even numbers:", even)
print("Odd numbers:", odd)



#remove negative numbers and numbers divisible by 3
numbers = [-1, 3, 34, -8, -9, 1]
result = []

for num in numbers:
    if num >= 0 and num % 3 != 0:
        result.append(num)

print(result)


#find the average, sum, count of list
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

total = sum(numbers)
count = len(numbers)
average = total / count

print("Sum:", total)
print("Count:", count)
print("Average:", average)


#take the divisors from 1 to 10 and check 1578693 is divisible or not if divisible -100 from it
number = 1578693

for i in range(1, 11):
    if number % i == 0:
        print(number, "is divisible by", i)
        number = number - 100
    else:
        print(number, "is not divisible by", i)

print("Final number:", number)






#"university" count vowels in it(21)
word = "university"
vowels = "aeiou"

count = 0

for ch in word:
    if ch in vowels:
        count += 1

print("Number of vowels:", count)

#print 89 using index and 59 to the list in 9th index
numbers = [10, 3, 5, 6, 7, 8, 9, 24, 3, 5, 6, 7, 89]
print(numbers[12])
numbers.insert(9, 59)
print(numbers)


#square elements of list
numbers = [-1, 3, 34, -8, -9, 1]

for num in numbers:
    print(num ** 2)
    
    
#take 2 numbers as input and 2 floor division
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Floor division:", a // b)


#find unique values
numbers = [10, 3, 5, 6, 7, 8, 9, 24, 3, 5, 6, 7, 89, 7, 8, 54, 621, 57, 24, 3, 5, 6, 4]

unique = []

for num in numbers:
    if numbers.count(num) == 1:
        unique.append(num)

print(unique)



