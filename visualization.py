"""Visualization helpers for sorting algorithm benchmarks."""
from algorithms.merge_sort import merge, merge_sort
from algorithms.quick_sort import partition, quick_sort
from pathlib import Path

import matplotlib.pyplot as plt  # pylint: disable=import-error


def plot_execution_times(
    results: list[dict[str, int | float]],
    title: str = "Merge Sort vs Quick Sort Execution Times",
) -> None:
    """
    Plots the execution times of sorting algorithms.

    Parameters:
    results (list): A list of dictionaries containing the results of sorting algorithms.
    title (str): The title of the plot.
    """

    sizes = [result["size"] for result in results]
    merge_times = [result["merge_sort_time"] for result in results]
    quick_times = [result["quick_sort_time"] for result in results]

    plt.figure(figsize=(10, 6))
    plt.plot(sizes, merge_times, marker="o", label="Merge Sort")
    plt.plot(sizes, quick_times, marker="s", label="Quick Sort")
    plt.title(title)
    plt.xlabel("Dataset Size (Number of Elements)")
    plt.ylabel("Median Execution Time (ms)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    Path("results").mkdir(exist_ok=True)
    plt.savefig(
        "results/sorting_algorithms_execution_times.png", dpi=300, bbox_inches="tight"
    )
    plt.show()
    plt.close()


def plot_memory_usage(
    results: list[dict[str, int | float]],
    title: str = "Merge Sort vs Quick Sort Peak Traced Memory Usage",
) -> None:
    """
    Plots the memory usage of sorting algorithms.

    Parameters:
    results (list): A list of dictionaries containing the results of sorting algorithms.
    title (str): The title of the plot.
    """

    sizes = [result["size"] for result in results]
    merge_memory = [result["merge_sort_memory"] for result in results]
    quick_memory = [result["quick_sort_memory"] for result in results]

    plt.figure(figsize=(10, 6))
    plt.plot(sizes, merge_memory, marker="o", label="Merge Sort")
    plt.plot(sizes, quick_memory, marker="s", label="Quick Sort")
    plt.yscale("log")
    plt.xscale("log")
    plt.title(title)
    plt.xlabel("Dataset Size (Number of Elements)")
    plt.ylabel("Median Peak Traced Memory Usage (KiB)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    Path("results").mkdir(exist_ok=True)
    plt.savefig(
        "results/sorting_algorithms_memory_usage.png", dpi=300, bbox_inches="tight"
    )
    plt.show()
    plt.close()

def capture_merge_snapshots(data: list[int]) -> list[list[int]]:
    """
    Capture snapshots of the merge sort process.
    """
    snapshots = [data.copy()]
    

    mid = len(data) // 2
    left_half = merge_sort(data[:mid])
    right_half = merge_sort(data[mid:])

    snapshots.append(left_half + right_half)

    merged = merge(left_half, right_half)
    snapshots.append(merged)
    return snapshots

def capture_quick_snapshots(data: list[int]) -> list[list[int]]:
    """
    Capture snapshots of the quick sort process.
    """
    working_data = data.copy()
    snapshots = [working_data.copy()]

    if len(working_data) > 1:
        low=0
        high=len(working_data)-1

        pivot_index = partition(working_data, low, high)
        snapshots.append(working_data.copy())

        quick_sort(working_data, low, pivot_index - 1)
        quick_sort(working_data, pivot_index + 1, high)
    else: 
        snapshots.append(working_data.copy())
        
    snapshots.append(working_data.copy())
    return snapshots
    
    
