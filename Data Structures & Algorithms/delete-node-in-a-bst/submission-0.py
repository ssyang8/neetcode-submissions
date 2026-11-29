class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root:
            return None

        # 1. 利用 BST 左小右大定位，并把修改后的子树重新接回父节点！
        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)
        else:
            # 2. 找到了要删除的节点 root，分 3 种情况处理：
            # 情况 A & B：没有左孩子（包含叶子节点），或没有右孩子 -> 直接让另一边顶上来
            if not root.left:
                return root.right
            if not root.right:
                return root.left

            # 情况 C：左右孩子都在 -> 去右子树一路向左找最小节点（后继节点）顶替
            successor = root.right
            while successor.left:
                successor = successor.left

            # 用接班人的值覆盖当前节点，再去右子树里删掉那个接班人
            root.val = successor.val
            root.right = self.deleteNode(root.right, successor.val)

        return root