class Solution:
    def connect(self, root: 'Node') -> 'Node':
        if root is None:
            return root
        q = [root]
        while q:
            nodes_in_level = len(q)
            cur_level = []
            for _ in range(nodes_in_level):
                current = q.pop(0)
                cur_level.append(current)
                if current.left:
                    q.append(current.left)
                if current.right:
                    q.append(current.right)
            total = len(cur_level)
            for idx, n in enumerate(cur_level):
                if idx < total - 1:
                    n.next = cur_level[idx + 1]
                else:
                    n.next = None
        return root