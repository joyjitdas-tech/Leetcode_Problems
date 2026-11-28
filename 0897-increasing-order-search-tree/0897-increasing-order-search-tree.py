# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def increasingBST(self, root: TreeNode | None) -> TreeNode | None:
        dummy = TreeNode(0)
        curr = dummy

        def inorder(root):
            nonlocal curr
            if root is None:
                return
            inorder(root.left)

            root.left = None
            curr.right = root
            curr = root
            inorder(root.right)
        inorder(root)
        return dummy.right