           # 1.Insertion Sort Code

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]          
        j = i - 1

        
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

    
        arr[j + 1] = key

    return arr



arr = [5, 2, 9, 1, 5, 6]

print("Original Array:", arr)


sorted_arr = insertion_sort(arr)

print("Sorted Array:", sorted_arr)



    

def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2


    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])


    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0


    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    
    result.extend(left[i:])
    result.extend(right[j:])

    return result



arr = [5, 2, 9, 1, 5, 6]

print("Original Array:", arr)


sorted_arr = merge_sort(arr)

print("Sorted Array:", sorted_arr)




def quick_sort(arr, low, high):
    if low < high:
        
        pi = partition(arr, low, high)

        
        quick_sort(arr, low, pi - 1)

        
        quick_sort(arr, pi + 1, high)


def partition(arr, low, high):
    pivot = arr[high]   # choose last element as pivot
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            
            arr[i], arr[j] = arr[j], arr[i]


    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1



arr = [5, 2, 9, 1, 5, 6]

print("Original Array:", arr)


quick_sort(arr, 0, len(arr) - 1)

print("Sorted Array:", arr)



        
           
import random

sizes = [1000, 5000, 10000]

for size in sizes:
    print("\nSize:", size)

    
    random_list = random.sample(range(1, 100000), size)


    sorted_list = sorted(random_list)

    
    reverse_list = sorted_list[::-1]

    
    print("Random:", random_list[:5])
    print("Sorted:", sorted_list[:5])
    print("Reverse:", reverse_list[:5])
    
    
    
          
          
import time


def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key



def measure_time(sort_function, arr):
    copy_arr = arr.copy()   

    start = time.time()
    sort_function(copy_arr)
    end = time.time()

    return (end - start) * 1000   



arr = [5, 2, 9, 1, 5, 6]

print("Original Array:", arr)


time_taken = measure_time(insertion_sort, arr)

print("Time taken:", time_taken, "ms")



       
          
import time


def insertion_sort(arr):
    arr.sort()

def merge_sort(arr):
    arr.sort()

def quick_sort(arr):
    arr.sort()


def measure_time(func, arr):
    start = time.time()
    func(arr.copy())
    end = time.time()
    return (end - start) * 1000


data = [5, 2, 9, 1, 5, 6]

print("Data:", data)

print("\nInsertion Sort Time:", measure_time(insertion_sort, data), "ms")
print("Merge Sort Time:", measure_time(merge_sort, data), "ms")
print("Quick Sort Time:", measure_time(quick_sort, data), "ms")