from visualization import (
    capture_merge_snapshots,
    capture_quick_snapshots,
)


def test_sorting_snapshots():
    data = [8, 3, 7, 1, 6, 2, 5, 4]
    expected = sorted(data)

    merge_snapshots = capture_merge_snapshots(data)
    quick_snapshots = capture_quick_snapshots(data)

    # Verify snapshot count
    assert len(merge_snapshots) == 3
    assert len(quick_snapshots) == 3

    # Verify original snapshots
    assert merge_snapshots[0] == data
    assert quick_snapshots[0] == data

    # Verify intermediate snapshots
    assert merge_snapshots[1] == [1, 3, 7, 8, 2, 4, 5, 6]
    assert quick_snapshots[1] == [3, 1, 2, 4, 6, 7, 5, 8]

    # Verify final snapshots
    assert merge_snapshots[-1] == expected
    assert quick_snapshots[-1] == expected