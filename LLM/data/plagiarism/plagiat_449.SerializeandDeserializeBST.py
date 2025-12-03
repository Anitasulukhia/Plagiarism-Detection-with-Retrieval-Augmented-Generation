class Codec:

    def serialize(self, root: 'TreeNode') -> str:
        """
        Transform a binary tree into a serialized string.
        """
        if root is None:
            return
        queue = [root]
        out = []
        while queue:
            node = queue.pop(0)
            if node is not None:
                out.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
            else:
                out.append('null')
        idx = len(out) - 1
        while idx >= 0 and out[idx].isalpha():
            out.pop()
            idx -= 1
        return ','.join(out)

    def deserialize(self, data: str) -> 'TreeNode':
        """
        Recover a binary tree from its serialized string.
        """
        if not data:
            return
        elements = data.split(',')
        root = None
        return self._build_tree(root, elements, 0, len(elements))

    def _build_tree(self, node, sequence, pos, total):
        """
        Helper for constructing a tree from sequence.
        """
        if pos < total:
            node = TreeNode(sequence[pos])
            node.left = self._build_tree(node.left, sequence, 2 * pos + 1, total)
            node.right = self._build_tree(node.right, sequence, 2 * pos + 2, total)
        return node

# Example usage:
# codec_instance = Codec()
# decoded_tree = codec_instance.deserialize(codec_instance.serialize(root))