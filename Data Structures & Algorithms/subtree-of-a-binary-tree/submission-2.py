class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # 辅助函数：专门判断 p 和 q 这两棵树是否“完全一模一样”
        def isSame(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
            # 1. 两个都为空 -> 一样
            if not p and not q:
                return True
            # 2. 只有一个为空，或者值不相等 -> 不一样
            if not p or not q or p.val != q.val:
                return False
            # 3. 当前节点值相等，必须左右子树也“同时”一模一样
            return isSame(p.left, q.left) and isSame(p.right, q.right)

        # 主函数逻辑：遍历大树 root 的每个节点作为起点
        if not root:
            return False
        
        # 只要满足下面三个条件之一（or）就算成功：
        # 1. 就从当前 root 开始，直接跟 subRoot 一模一样
        # 2. 去 root 的左子树里找完整的 subRoot
        # 3. 去 root 的右子树里找完整的 subRoot
        return (
            isSame(root, subRoot)
            or self.isSubtree(root.left, subRoot)
            or self.isSubtree(root.right, subRoot)
        )