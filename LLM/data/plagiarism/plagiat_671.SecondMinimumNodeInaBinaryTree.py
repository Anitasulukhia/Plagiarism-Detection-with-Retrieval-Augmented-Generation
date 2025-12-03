class Solution:
    def findSecondMinimumValue(self, root: 'TreeNode') -> int:
        values = []
        self._dfs(root, values)
        # After collecting unique values, sort and check the second minimum
        if len(values) > 1:
            values.sort()
            return values[1]
        return -1

    def _dfs(self, node, vals):
        if node is None:
            return
        if node.val not in vals:
            vals.append(node.val)
        if node.left is not None:
            self._dfs(node.left, vals)
        if node.right is not None:
            self._dfs(node.right, vals)