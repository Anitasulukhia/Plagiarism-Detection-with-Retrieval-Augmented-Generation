class Solution:
    def postorderTraversal(self, node: 'TreeNode') -> 'List[int]':
        result = []
        self._helper(node, result)
        return result

    def _helper(self, current, result_arr):
        if current is None:
            return
        self._helper(current.left, result_arr)
        self._helper(current.right, result_arr)
        result_arr.append(current.val)