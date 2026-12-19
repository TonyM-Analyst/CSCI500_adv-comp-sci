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

def capture_quick_snapshots(
    data: list[int],
) -> tuple[list[list[int]], int | None]:
    """
    Capture snapshots of the quick sort process

    Args:
        data: The original list of integers to be sorted.

    Returns:
        A tuple containing the sorting snapshots and the
        pivot index after the first partition.
    """
    working_data = data.copy()
    snapshots = [working_data.copy()]

    if len(working_data) <= 1:
        return snapshots, None

    low = 0
    high = len(working_data) - 1

    # Capture the initial partition and pivot position
    pivot_index = partition(working_data, low, high)
    snapshots.append(working_data.copy())

    # Sort the remaining partitions
    quick_sort(working_data, low, pivot_index - 1)
    quick_sort(working_data, pivot_index + 1, high)

    # Capture the fully sorted dataset
    snapshots.append(working_data.copy())

    return snapshots, pivot_index

def plot_sorting_stages(
    snapshots: list[list[int]],
    algorithm_name: str,
    stage_names: list[str],
    filename: str,
    pivot_index: int | None = None,
) -> None:
    """
    Plot snapshots of the sorting process.

    Args:
        snapshots: Lists containing each sorting stage.
        algorithm_name: Name of the sorting algorithm.
        stage_names: Individual subplot titles.
        filename: Exported image filename.
        pivot_index: Optional pivot position for quick sort.
    """
    fig, axes = plt.subplots(
        nrows=len(snapshots),
        ncols=1,
        figsize=(10, 9),
        sharey=True,
        squeeze=False,
    )

    colors = ["#2563EB", "#F59E0B", "#16A34A"]

    fig.suptitle(
        f"{algorithm_name} — Sorting Stages",
        fontsize=16,
        fontweight="bold",
    )

    # Create and format each individual subplot
    for i, snapshot in enumerate(snapshots):
        ax = axes[i, 0]

        bars = ax.bar(
            range(len(snapshot)),
            snapshot,
            color=colors[i],
        )

        # Highlight the boundary between sorted halves
        if algorithm_name == "Merge Sort" and i == 1:
            midpoint = len(snapshot) // 2

            ax.axvline(
                x=midpoint - 0.5,
                color="black",
                linestyle="--",
                linewidth=1.5,
                label="Merge Boundary",
            )

            ax.legend(loc="upper left")

        # Highlight the pivot after the first partition
        elif (
            algorithm_name == "Quick Sort"
            and i == 1
            and pivot_index is not None
        ):
            bars[pivot_index].set_color("#DC2626")

            bars[pivot_index].set_label(
                f"Pivot = {snapshot[pivot_index]}"
            )

            ax.legend(loc="upper left")

        # Format each subplot
        ax.set_title(stage_names[i])
        ax.set_ylabel("Value")
        ax.set_xticks(range(len(snapshot)))
        ax.bar_label(bars, padding=3)
        ax.set_ylim(0, max(snapshot, default=1) * 1.2)
        ax.grid(axis="y", alpha=0.3)
        ax.set_axisbelow(True)

    # Apply formatting to the overall figure
    axes[-1, 0].set_xlabel("Element Index")

    fig.tight_layout(rect=[0, 0, 1, 0.95])

    # Create the results directory if it does not exist
    Path("results").mkdir(exist_ok=True)

    # Export the visualization
    fig.savefig(
        Path("results") / filename,
        dpi=300,
        bbox_inches="tight",
    )

    plt.show()
    plt.close(fig)