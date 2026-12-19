def merge(left: list[int], right: list[int]) -> list[int]:
    """
    Merge two sorted lists into a single sorted list.
    
    Args:
        left (list[int]): The first sorted list.
        right (list[int]): The second sorted list.
    
    Returns:
        list[int]: A merged and sorted list containing all elements from both input lists.
    """
    merged = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    
    # Append any remaining elements from left or right
    merged.extend(left[i:])
    merged.extend(right[j:])
    
    return merged

def merge_sort(arr: list[int]) -> list[int]:
    """
    Sort a list of integers using the merge sort algorithm.
    
    Args:
        arr (list[int]): The list of integers to be sorted.
    
    Returns:
        list[int]: A sorted list of integers.
    """
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])
    
    return merge(left_half, right_half)