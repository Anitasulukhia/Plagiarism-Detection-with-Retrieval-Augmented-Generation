from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy1 = float('inf')
        buy2 = float('inf')
        profit1 = 0
        profit2 = 0
        for p in prices:
            buy1 = min(buy1, p)
            profit1 = max(profit1, p - buy1)
            buy2 = min(buy2, p - profit1)
            profit2 = max(profit2, p - buy2)
        return profit2