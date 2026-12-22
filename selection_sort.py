def selection_sort(data):
    n = len(data)

    for i in range(n):
        min_index = i

        for j in range(i+1, n):
            if data[j] < data[min_index]:
                min_index = j

        data[i], data[min_index] = data[min_index], data[i]

    return data
numbers = [5, 3, 8, 2, 1]
result = selection_sort(numbers)
print("Sorted list:", result)