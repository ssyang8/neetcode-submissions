from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        ans = []
        q = deque([root])

        while q:
            level = []
            # 1. 锁死当前层的节点数量，只弹出这一层的节点
            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.val)

                # 2. 顺手把下一层的左右孩子排进队尾（注意判空）
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

            ans.append(level)

        return ans