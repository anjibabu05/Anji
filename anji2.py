
target = 40 
middle = 30
for i in range(len(numbers)):
    if i < middle:
        if numbers[i] == target:
            print("found at index", i)
    else:
        print("number not found")
        
        
        
        
        
        
        
        
        
        
#create a list and find numbers divisible by 2
#create a list of 7 values and insert 2 values to 4th and 6th index
#create a list and reverse the list
#print a dictionary


#create a list and find numbers divisible by 2 
numbers = [12, 7, 22, 15, 40, 55, 88, 93]

divisible_by_2 = [num for num in numbers if num % 2 == 0]

print("Numbers divisible by 2:", divisible_by_2)     
        

        
#create a list of 7 values and insert 2 values to 4th and 6th index
my_list = ['A', 'B', 'C', 'D', 'E', 'F', 'G']

my_list.insert(6, "6")

my_list.insert(4, "4")

print(my_list)




#create a list and reverse the list
my_list = [10, 20, 30, 40, 50]

my_list.reverse()

print(my_list)




#print a dictionary
my_dict = {"name": "Alice", "age": 25, "city": "New York"}
print(my_dict)













def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                

numbers = [5, 3, 4, 1]
bubble_sort(numbers)
print(numbers)






















def selection_sort(arr):
    for i in range(len(arr)):
        min_index = i
        for j in range(i+1, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
        
numbers = [5, 3, 4, 1]
selection_sort(numbers)
print(numbers)










def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j>= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            j -= 1
            arr[j+1] = key
            
numbers = [5, 3, 4, 1]
insertion_sort(numbers)
print(numbers)








def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j>= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            j -= 1
            arr[j+1] = key
            
numbers = [5, 3, 4, 1]
insertion_sort(numbers)
print(numbers)