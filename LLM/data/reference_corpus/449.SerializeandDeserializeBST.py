
class Codec:

    def serialize(self, root: TreeNode) -> str:
        """Encodes a tree to a single string.
        """
        if not root:
            return
        data = ""
        queue = [root]
        values = []
        while queue:
            current = queue.pop(0)
            if current:
                values.append(str(current.val))
            else:
                values.append('null')
            if current:
                queue.append(current.left)
                queue.append(current.right)
        length = len(values) - 1
        while values[length].isalpha():
            values.pop()
            length -= 1       
        return ','.join(values)

    def deserialize(self, data: str) -> TreeNode:
        """Decodes your encoded data to tree.
        """
        if not data:
            return
        data = data.split(',')
        i = 0
        count = len(data)
        root = None
        return self.constructTree(root, data, i, count)

    def constructTree(self, root, data, i, count):
        """Construct tree function.
        """
        if i < count:
            root = TreeNode(data[i])
            root.left = self.constructTree(root.left, data, 2 * i + 1, count)
            root.right = self.constructTree(root.right, data, 2 * i + 2, count)
        return root


# Your Codec object will be instantiated and called as such:
# codec = Codec()
# codec.deserialize(codec.serialize(root))
