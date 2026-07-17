"""
Longest Common Prefix (LCP) — find the longest prefix shared by all strings.

Time Complexity:  O(S)  where S = sum of lengths of all strings
Space Complexity: O(1)  excluding the output string
"""


def longest_common_prefix(strs: list[str]) -> str:
    """
    Return the longest common prefix among all strings in the list.

    Compares characters column-by-column (vertical scanning): for each
    index, check whether every string has the same character at that
    position. Stops at the first mismatch or when any string runs out.

    Args:
        strs: List of strings to compare.

    Returns:
        The longest common prefix, or "" if the list is empty or no
        prefix is shared.
    """
    if not strs:
        return ""

    # Use the first string as the reference for prefix length
    first = strs[0]

    for i, char in enumerate(first):
        for s in strs[1:]:
            # Mismatch or another string is shorter than index i
            if i >= len(s) or s[i] != char:
                return first[:i]

    # Entire first string is a prefix of every other string
    return first


# ---------------------------------------------------------------------------
# Test cases
# ---------------------------------------------------------------------------

def _run_tests() -> None:
    """Verify longest_common_prefix against known inputs."""

    assert longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert longest_common_prefix(["dog", "racecar", "car"]) == ""
    assert longest_common_prefix(["interspecies", "interstellar", "interstate"]) == "inters"
    assert longest_common_prefix(["throne", "throne"]) == "throne"
    assert longest_common_prefix(["hello"]) == "hello"
    assert longest_common_prefix([]) == ""
    assert longest_common_prefix(["", "b"]) == ""
    assert longest_common_prefix(["a"]) == "a"
    assert longest_common_prefix(["ab", "a"]) == "a"
    assert longest_common_prefix(["same", "same", "same"]) == "same"

    print("All tests passed.")


if __name__ == "__main__":
    _run_tests()

    examples = [
        ["flower", "flow", "flight"],
        ["dog", "racecar", "car"],
        ["interspecies", "interstellar", "interstate"],
    ]
    for strs in examples:
        print(f"{strs!r} -> {longest_common_prefix(strs)!r}")
