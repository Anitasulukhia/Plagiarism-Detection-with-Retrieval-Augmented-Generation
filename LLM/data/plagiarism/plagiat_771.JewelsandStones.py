class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        idx = len(jewels) - 1
        jewel_count = 0
        while idx >= 0:
            if jewels[idx] in stones:
                jewel_count += stones.count(jewels[idx])
            idx -= 1
        return jewel_count

# Execution time: approximately 32 ms, moderate performance for this problem.
# Memory utilization: about 13.7 MB.

class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        total = 0
        for ch in jewels:
            total += stones.count(ch)
        return total

# Execution time: roughly 24 ms, very efficient versus competition.
# Memory footprint: approximately 13.5 MB.

class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        return sum(stones.count(c) for c in jewels)