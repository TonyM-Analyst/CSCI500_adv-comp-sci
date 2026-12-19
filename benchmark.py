import tracemalloc
from collections.abc import Callable
from time import perf_counter


def measure_sorting_time(algorithm: Callable, data: list[int], *args: int) -> float:
    """
    Measures the time taken by a sorting function to sort an array.

    Parameters:
    algorithm (Callable): The sorting function to be measured.
    data (list): The array to be sorted.
    *args (int): Additional arguments for the sorting function.

    Returns:
    float: The execution time taken in milliseconds.
    """
    start_time = perf_counter()
    result = algorithm(data, *args)
    end_time = perf_counter()
    result_time = end_time - start_time
    return result_time * 1000

def measure_memory_usage(algorithm: Callable, data: list[int], *args: int) -> float:
    """
    Measures the peak memory usage of a sorting function.

    Parameters:
    algorithm (Callable): The sorting function to be measured.
    data (list): The array to be sorted.
    *args (int): Additional arguments for the sorting function.

    Returns:
    float: The peak memory usage in kilobytes.
    """
    tracemalloc.start()
    result = algorithm(data, *args)
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak / 1024  # Convert bytes to kilobytes    