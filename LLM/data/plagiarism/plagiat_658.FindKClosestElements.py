from typing import List

class Solution:

    def findClosestElements(self, nums: List[int], count: int, target: int) -> List[int]:
        n = len(nums)
        left = 0
        right = n - 1

        while left + 1 < right:
            mid = (left + right) // 2
            if nums[mid-1] <= target <= nums[mid]:
                left, right = self._select_range(nums, mid, count, target, n)
                return nums[left : right+1]
            if target < nums[mid]:
                right = mid
            else:
                left = mid

        if left == 0:
            return nums[:min(count, n)]
        if right == n - 1:
            return nums[-count:]

    def _select_range(self, nums, idx, count, target, n):
        indices = []
        left_delta = 1
        right_delta = 0

        while count > 0:
            if idx + right_delta > n - 1:
                indices.sort()
                return indices[0] - count, indices[-1]
            if idx - left_delta >= 0 and target - nums[idx-left_delta] <= nums[idx+right_delta] - target:
                indices.append(idx-left_delta)
                left_delta += 1
            else:
                indices.append(idx+right_delta)
                right_delta += 1
            count -= 1
        indices.sort()
        return indices[0], indices[-1]