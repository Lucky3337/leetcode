# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        summ_leaves = 0
        if root.left:
            if not root.left.left and not root.left.right:
                summ_leaves += root.left.val
            else:
                summ_leaves += self.sumOfLeftLeaves(root.left)

        summ_leaves += self.sumOfLeftLeaves(root.right)
        return summ_leaves
