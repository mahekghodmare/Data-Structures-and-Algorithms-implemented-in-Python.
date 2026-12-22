def insertion_sort(data):
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1
        while j >= 0 and data[j] > key:
            data[j + 1] = data[j]
            j = j - 1

        data[j + 1] = key
    return data
numbers = [5, 3, 8, 2, 1]
result = insertion_sort(numbers)
print("Sorted list:", result)