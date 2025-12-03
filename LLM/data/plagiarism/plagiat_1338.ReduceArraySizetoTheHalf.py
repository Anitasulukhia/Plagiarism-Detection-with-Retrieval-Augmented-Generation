from typing import List

class Solution:
    def minSetSize(self, arr: List[int]) -> int:
        freq = dict()
        to_remove = len(arr) // 2
        # Count the frequency of each number in arr
        for n in arr:
            freq[n] = freq.get(n, 0) + 1
        sorted_counts = sorted(freq.values(), reverse=True)
        total = 0
        removed = 0
        # Remove numbers with highest frequencies first
        for count in sorted_counts:
            total += count
            removed += 1
            if total >= to_remove:
                return removed