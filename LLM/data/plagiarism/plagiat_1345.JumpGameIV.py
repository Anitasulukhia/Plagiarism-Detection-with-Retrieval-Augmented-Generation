from typing import List

class Solution:
    def minJumps(self, arr: List[int]) -> int:
        # Mapping from value to list of their indices
        value_to_indices = {}
        seen = set()
        q = [[0, 0]]  # [current position, number of steps so far]
        n = len(arr)
        for idx, val in enumerate(arr):
            value_to_indices.setdefault(val, []).append(idx)
        while q:
            curr_idx, num_steps = q.pop(0)
            if curr_idx == n - 1:
                break
            # Jump to all indices having the same value
            dest_indices = value_to_indices.get(arr[curr_idx], [])
            if dest_indices:
                for next_idx in dest_indices:
                    if next_idx not in seen:
                        seen.add(next_idx)
                        q.append([next_idx, num_steps + 1])
                value_to_indices[arr[curr_idx]] = []
            # Try step to the left
            left = curr_idx - 1
            if left > 0 and left not in seen:
                seen.add(left)
                q.append([left, num_steps + 1])
            # Try step to the right
            right = curr_idx + 1
            if right not in seen:
                seen.add(right)
                q.append([right, num_steps + 1])
        return num_steps