from typing import List

class Solution:
    def constructArray(self, n: int, k: int) -> List[int]:
        res = []
        seen = set()
        left = 1
        right = k + 1
        # Alternately add smallest and largest unused numbers from 1 to k+1
        while left <= right:
            res.append(left)
            seen.add(left)
            left += 1
            if left <= right:
                res.append(right)
                seen.add(right)
                right -= 1
        # Fill remaining values incrementally
        for num in range(k + 2, n + 1):
            res.append(num)
        return res