from collections import Counter

class Solution:
    def threeSumMulti(self, nums: list[int], tgt: int) -> int:
        result = 0
        freq = Counter(nums)
        unique_vals = list(freq.keys())
        n = len(unique_vals)
        MOD = 10**9 + 7

        for x in range(n):
            for y in range(x, n):
                z = tgt - unique_vals[x] - unique_vals[y]
                if z in freq:
                    if unique_vals[x] == unique_vals[y] == z:
                        result += freq[unique_vals[x]] * (freq[unique_vals[x]]-1) * (freq[unique_vals[x]]-2) // 6
                    elif unique_vals[x] == unique_vals[y]:
                        result += freq[z] * freq[unique_vals[x]] * (freq[unique_vals[x]]-1) // 2
                    elif unique_vals[x] < z and unique_vals[y] < z:
                        result += freq[unique_vals[x]] * freq[unique_vals[y]] * freq[z]

        return result % MOD