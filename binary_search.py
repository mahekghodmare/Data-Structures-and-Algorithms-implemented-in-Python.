def binary_search(data, target):
    low = 0
    high = len(data) - 1
    while low <= high:
        mid = (low + high) // 2

        if data[mid] == target:
            return mid

        elif data[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1
my_list = [5, 8, 12, 16, 23, 38]
target = 16
result = binary_search(my_list, target)
if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")