"""
Merge Sort implementation from scratch.

Time Complexity:
    - Best case:    O(n log n)
    - Average case: O(n log n)
    - Worst case:   O(n log n)

Space Complexity: O(n) — the merge step allocates a temporary array.
"""


def merge(left: list, right: list) -> list:
    """
    Merge two sorted lists into a single sorted list.

    Uses two pointers to compare elements from each half and
    append the smaller one to the result.
    """
    merged = []
    i = j = 0

    # Walk both lists while both have elements remaining
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # One list is exhausted; append whatever remains from the other
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def merge_sort(arr: list) -> list:
    """
    Sort a list in ascending order using the Merge Sort algorithm.

    Divide:  Split the array in half recursively until sub-arrays
             have 0 or 1 element (already sorted by definition).
    Conquer: Merge adjacent sorted halves back together.

    Args:
        arr: List of comparable elements.

    Returns:
        A new list containing the sorted elements.
    """
    # Base case — empty or single-element lists are already sorted
    if len(arr) <= 1:
        return arr[:]

    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    return merge(left_half, right_half)


# ---------------------------------------------------------------------------
# Test cases
# ---------------------------------------------------------------------------

def _run_tests() -> None:
    """Run a suite of assertions to verify merge_sort correctness."""

    # Basic unsorted input
    assert merge_sort([38, 27, 43, 3, 9, 82, 10]) == [3, 9, 10, 27, 38, 43, 82]

    # Already sorted
    assert merge_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

    # Reverse sorted
    assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

    # All equal elements (stable tie-breaking via <= in merge)
    assert merge_sort([7, 7, 7, 7]) == [7, 7, 7, 7]

    # Single element
    assert merge_sort([42]) == [42]

    # Empty list
    assert merge_sort([]) == []

    # Negative numbers
    assert merge_sort([0, -3, 5, -1, 2]) == [-3, -1, 0, 2, 5]

    # Strings (any comparable type works)
    assert merge_sort(["banana", "apple", "cherry"]) == ["apple", "banana", "cherry"]

    # Original list is not mutated
    original = [3, 1, 4, 1, 5]
    result = merge_sort(original)
    assert original == [3, 1, 4, 1, 5]
    assert result == [1, 1, 3, 4, 5]

    print("All tests passed.")


if __name__ == "__main__":
    _run_tests()

    # Demo
    sample = [38, 27, 43, 3, 9, 82, 10]
    print(f"Unsorted: {sample}")
    print(f"Sorted:   {merge_sort(sample)}")
