def partition(arr: list[int], low: int, high: int) -> int:
    """
    Partition the array for quicksort.
    
    Args:
        arr (list[int]): The list of integers to be partitioned.
        low (int): The starting index of the segment to be partitioned.
        high (int): The ending index of the segment to be partitioned.
    
    Returns:
        int: The index of the pivot element after partitioning.
    """
    pivot = arr[high]  # Choose the last element as pivot
    i = low - 1  
    
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]  # Swap if element is smaller than or equal to pivot
    
    arr[i + 1], arr[high] = arr[high], arr[i + 1]  # Swap the pivot element with the element at i + 1
    return i + 1

def quick_sort(arr: list[int], low: int, high: int) -> None:
    """
    Sort the array using the quicksort algorithm.
    
    Args:
        arr (list[int]): The list of integers to be sorted.
        low (int): The starting index of the segment to be sorted.
        high (int): The ending index of the segment to be sorted.
    """
    if low < high:
        pi = partition(arr, low, high)  # Partitioning index
        
        quick_sort(arr, low, pi - 1)  # Recursively sort elements before partition
        quick_sort(arr, pi + 1, high)  # Recursively sort elements after partition