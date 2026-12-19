from statistics import median

from algorithms.merge_sort import merge_sort
from algorithms.quick_sort import quick_sort
from benchmark import measure_memory_usage, measure_sorting_time
from dataset import generate_dataset
from visualization import (
    plot_execution_times, 
    plot_memory_usage,
    capture_merge_snapshots,
    capture_quick_snapshots,
    plot_sorting_stages
)


def run_benchmark(size: int, trials: int = 5) -> dict[str, int | float]:
    """
    Run a benchmark to compare the performance of merge sort and quick sort on a dataset of random integers.

    Args:
        size (int): The size of the dataset to be generated for benchmarking.
        trials (int): The number of trials to run for each sorting algorithm.

    Returns:
        dict[str, int | float]: Dataset size, trial count,
            median execution times in milliseconds, and
            median peak memory usage in KiB.

    Raises:
        ValueError: If trials is less than one.
    """
    if trials < 1:
        raise ValueError("Number of trials must be at least 1.")

    benchmark_data = generate_dataset(size=size, min_value=1, max_value=10000, seed=42)

    merge_times: list[float] = []
    quick_times: list[float] = []

    merge_memory: list[float] = []
    quick_memory: list[float] = []

    # Measure sorting times
    for _ in range(trials):
        merge_times.append(measure_sorting_time(merge_sort, benchmark_data.copy()))
        quick_times.append(
            measure_sorting_time(
                quick_sort, benchmark_data.copy(), 0, len(benchmark_data) - 1
            )
        )
        merge_memory.append(measure_memory_usage(merge_sort, benchmark_data.copy()))
        quick_memory.append(
            measure_memory_usage(
                quick_sort, benchmark_data.copy(), 0, len(benchmark_data) - 1
            )
        )
        # use median to get a more robust measure of central tendency for sorting times
    merge_sort_time = median(merge_times)
    quick_sort_time = median(quick_times)
    merge_sort_memory = median(merge_memory)
    quick_sort_memory = median(quick_memory)

    print("\n========== PERFORMANCE ==========")
    print(f"Benchmark dataset size: {len(benchmark_data):,}")
    print(f"Number of trials: {trials}")

    print("\n========== Median Execution Times ==========")
    print(f"Merge Sort Time: {merge_sort_time:.4f} ms")
    print(f"Quick Sort Time: {quick_sort_time:.4f} ms")

    print("\n========== Median Peak Memory ==========")
    print(f"Merge Sort Memory Usage: {merge_sort_memory:.2f} KiB")
    print(f"Quick Sort Memory Usage: {quick_sort_memory:.2f} KiB")

    return {
        "size": size,
        "trials": trials,
        "merge_sort_time": merge_sort_time,
        "quick_sort_time": quick_sort_time,
        "merge_sort_memory": merge_sort_memory,
        "quick_sort_memory": quick_sort_memory,
    }


def verify_sort(actual: list[int], expected: list[int]) -> str:
    """
    Verify the results of the sorting algorithms against the expected sorted dataset.
    """
    if actual == expected:
        return "PASSED"
    else:
        return "FAILED"


def demonstrate_sorting() -> None:
    """
    Generate a dataset of random integers, sort it using merge sort and quick sort, and compare the results with the expected sorted dataset.
    """
    data = generate_dataset(size=10, min_value=1, max_value=100, seed=42)

    expected_sorted_data = sorted(data)

    # copy merge sorted data to avoid in-place sorting affecting the original dataset
    merge_data = data.copy()
    # make a copy of the original data for quick sort to avoid in-place sorting affecting the original dataset
    quick_sorted_data = data.copy()

    # execute sorting algorithms
    merge_sorted_data = merge_sort(merge_data)

    quick_sort(quick_sorted_data, 0, len(quick_sorted_data) - 1)

    # verification of results

    merge_sort_result = verify_sort(merge_sorted_data, expected_sorted_data)
    quick_sort_result = verify_sort(quick_sorted_data, expected_sorted_data)

    
        # Capture sorting process snapshots
    merge_snapshots = capture_merge_snapshots(data)
    quick_snapshots, pivot_index = capture_quick_snapshots(data)

    # Visualize merge sort stages
    plot_sorting_stages(
        snapshots=merge_snapshots,
        algorithm_name="Merge Sort",
        stage_names=[
            "Original Dataset",
            "Sorted Left and Right Halves",
            "Fully Sorted Dataset",
        ],
        filename="merge_sort_stages.png",
    )

    # Visualize quick sort stages
    plot_sorting_stages(
        snapshots=quick_snapshots,
        algorithm_name="Quick Sort",
        stage_names=[
            "Original Dataset",
            "After First Partition",
            "Fully Sorted Dataset",
        ],
        filename="quick_sort_stages.png",
        pivot_index=pivot_index,
    )
    

    print("\n========== DATASET INFORMATION ==========")
    print(f"dataset size: {len(data)}")
    print(f"Original dataset: {data}")
    print(f"Expected Results: {expected_sorted_data}")
    print("\n========== MERGE SORT ==========")
    print(f"Merge Sort Results: {merge_sorted_data}")
    print(f"\nMerge Sort Verification: {merge_sort_result}")
    print("\n========== QUICK SORT ==========")
    print(f"Quick Sort Results: {quick_sorted_data}")
    print(f"Quick Sort Verification: {quick_sort_result}")

def main() -> None:
    """
    Main function to demonstrate sorting algorithms.
    """
    demonstrate_sorting()

    # dataset_sizes = [10, 100, 1_000, 10_000, 25_000, 50_000, 100_000]
    # results = []
    # for size in dataset_sizes:
    #     print(f"\n=== Benchmarking with dataset size: {size} ===")
    #     result = run_benchmark(size)
    #     results.append(result)

    # # generate a plot of the execution times for merge sort and quick sort
    # plot_execution_times(results)

    # # generate a plot of the memory usage for merge sort and quick sort
    # plot_memory_usage(results)

    # print("\n========== Debugging ==========")
    # print(f"\nTotal benchmark results: {len(results)}")
    # print(f"First benchmark result: {results[0]}")
    # print(f"Last benchmark result: {results[-1]}")


if __name__ == "__main__":
    main()
