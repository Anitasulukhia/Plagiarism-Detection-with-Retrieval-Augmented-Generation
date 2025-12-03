class Solution:
    def maxPathSum(self, root: 'TreeNode') -> int:
        self.max_result = float('-inf')  # Use negative infinity for clarity
        self._dfs_calc(root)
        return self.max_result

    def _dfs_calc(self, node):
        if node is None:
            return 0
        # Recursively calculate max path sum of left and right subtrees
        leftSum = self._dfs_calc(node.left)
        rightSum = self._dfs_calc(node.right)

        # Compute the max single path that can be used for parent paths
        single_max = max(node.val, node.val + max(leftSum, rightSum))
        # Compute the max value of a path passing through this node
        total_max = max(single_max, node.val + leftSum + rightSum)

        # Update global max_result if necessary
        if total_max > self.max_result:
            self.max_result = total_max

        return single_max