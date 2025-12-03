class Solution:
    def pruneLeafNodes(self, node: 'TreeNode', tgt: int) -> 'TreeNode':
        self._helper(node, tgt)
        if node and node.val == tgt and node.left is None and node.right is None:
            node = None
        return node

    def _helper(self, curr, tgt):
        if curr is None:
            return
        self._helper(curr.left, tgt)
        self._helper(curr.right, tgt)
        # Check if left child should be removed
        if curr.left and curr.left.val == tgt and curr.left.left is None and curr.left.right is None:
            curr.left = None
        # Check if right child should be removed
        if curr.right and curr.right.val == tgt and curr.right.left is None and curr.right.right is None:
            curr.right = None