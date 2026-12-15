def mergeSort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left_half = mergeSort(arr[:mid])
    right_half = mergeSort(arr[mid:])
    l = r = 0
    sorted_arr = []
    while l < len(left_half) and r < len(right_half):
        if left_half[l] < right_half[r]:
            sorted_arr.append(left_half[l])
            l += 1
        else:
            sorted_arr.append(right_half[r])
            r += 1
    # Append any remaining elements from either half
    sorted_arr.extend(left_half[l:])
    sorted_arr.extend(right_half[r:])
    return sorted_arr
